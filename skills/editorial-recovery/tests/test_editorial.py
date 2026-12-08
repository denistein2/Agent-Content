import copy
import io
import json
import shutil
import sys
import tempfile
import unittest
from concurrent.futures import ThreadPoolExecutor
from contextlib import redirect_stderr, redirect_stdout
from datetime import datetime, timedelta
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from custody import CustodyError, recover, stage
from discover import parse_feed
from editorial import (EXPERIMENTS, METRICS, REGIONS, REQUIRED_DECISIONS, TOPICS, assess,
                       assess_readback, draft_digest, load_json, main, rate_per_thousand)

END = '2026-12-07T18:00:00-03:00'
EVENT = '2026-12-07T12:00:00-03:00'
PUBLISHED = '2026-12-07T13:00:00-03:00'


def approved(ref='fixture:read'):
    return {'status': 'PASS', 'note': 'Evidência sintética de teste', 'ref': ref, 'checked_at': END}


def source(claim):
    return {'status': 'READ', 'url': 'https://publisher.example/news', 'consulted_at': END,
            'published_at': PUBLISHED, 'title': 'Publicação de teste', 'publisher': 'Fonte sintética',
            'primary': True, 'independence_group': 'fixture-a', 'claim': claim, 'excerpt': 'Trecho de teste'}


def fixture():
    claim = 'Um fabricante fictício apresentou uma ferramenta de teste.'
    item = {'id': 'item-1', 'claim': claim, 'topic': 'ai', 'region': 'WORLD', 'kind': 'NEWS',
            'sensitive': False, 'event_at': EVENT, 'evidence': [source(claim)]}
    searches = [{'region': region, 'topic': topic, 'url': 'https://publisher.example/archive',
                 'consulted_at': END, 'note': 'Revisão sintética do cenário',
                 'result': 'REVIEWED' if (region, topic) == ('WORLD', 'ai') else 'NO_CONFIRMED_EVENT'}
                for region in REGIONS for topic in TOPICS]
    data = {
        'schema_version': 1, 'id': 'AC-TESTE-RECUPERACAO', 'revision': 1, 'created_at': END,
        'timezone': 'America/Sao_Paulo', 'mode': 'TEST', 'classification': 'SANITIZED', 'destination': 'PRIVATE',
        'hypotheses': ['A amostra é inteiramente fictícia.'], 'pending': [], 'next_steps': ['Validar recuperação.'],
        'run_refs': ['fixture:unit-test'], 'radar': {'window_hours': 48, 'items': [item], 'searches': searches},
        'draft': {'text': 'Rascunho sintético para conferir acentuação e revisão.', 'claim_ids': ['item-1'],
                  'subject': 'teste', 'candidate_tag': 'Tecnologia', 'trending_now_ref': None,
                  'audience': 'Equipe de teste', 'comment_motivation': 'Opinar sobre um rascunho',
                  'community': {'status': 'N/A', 'note': 'Teste sem seleção de comunidade'}},
        'human_review': {'status': 'PENDING'},
        'policy_decisions': [{'id': name, 'status': 'APPROVED', 'approval_ref': 'fixture:approval',
                              'authority': 'Operador de teste', 'value': 'Apenas em fixture', 'approved_at': EVENT}
                             for name in REQUIRED_DECISIONS],
        'lab': {**approved(), 'tabs_read': ['IDEIAS', 'TESTES', 'CALENDARIO 14D']},
        'experiment_protocols': [], 'posts': [], 'observations': [],
        'official_algorithm': {'status': 'NOT_VERIFIED', 'note': 'Sem sinais alegados na fixture.'},
        'microbenchmark': {'status': 'N/A', 'note': 'Fora do cenário sintético.'},
        'external_calculator': {'status': 'BLOCKED', 'note': 'Sem calculadora validada.'},
        'publication_executed': False, 'scheduling_executed': False,
    }
    return data


def measured_fixture(pairs=0):
    data = fixture()
    experiment = EXPERIMENTS[0]
    protocol = {'id': experiment, 'approval_ref': 'fixture:protocol', 'checkpoints_hours': [1],
                'tolerance_minutes': 0, 'pairs': [], 'variable': 'hook', 'comparison_checkpoint_hours': 1}
    data['experiment_protocols'].append(protocol)
    for n in range(max(1, pairs * 2)):
        published = datetime.fromisoformat(EVENT) - timedelta(hours=6) + timedelta(minutes=n * 10)
        key = f'fixture-{n}'
        variant = 'A' if (n + n // 2) % 2 == 0 else 'B'
        data['posts'].append({'id': key, 'status': 'PUBLISHED', 'experiment_id': experiment,
                              'record_ref': 'fixture:publication', 'published_at': published.isoformat(),
                              'url': f'https://publisher.example/{key}', 'variant': variant, 'controls_ref': 'fixture:controls'})
        data['observations'].append({'post_id': key, 'checkpoint_hours': 1, 'scope': 'POST',
                                     'observed_at': (published + timedelta(hours=1)).isoformat(), 'ref': 'fixture:measurement',
                                     'views': 800, 'events': {**dict.fromkeys(METRICS, 0), 'shares': 4}})
    for i in range(pairs):
        first, second = data['posts'][i * 2:i * 2 + 2]
        protocol['pairs'].append({post['variant'].lower(): post['id'] for post in (first, second)})
    return data


class EditorialTest(unittest.TestCase):
    def test_valid_draft_and_partial_ranking(self):
        result = assess(fixture())
        self.assertEqual(result['editorial_status'], 'READY_FOR_HUMAN_REVIEW')
        self.assertEqual(result['ranking'], ['item-1'])
        self.assertEqual(result['ranking_open_slots'], 4)
        self.assertEqual(result['global'], 'PARTIAL')
        self.assertEqual(result['gates']['human_review'], 'NOT_VERIFIED')

    def test_radar_rejects_unsupported_news(self):
        def feed_broken(item):
            item['evidence'] = [{'status': 'UNAVAILABLE', 'url': 'https://publisher.example/news',
                                 'consulted_at': END, 'error': 'fixture:404'}]

        cases = {
            'broken': (feed_broken, 'SOURCE_UNAVAILABLE'),
            'invalid_source_url': (lambda i: i['evidence'][0].update(url='file:///example'), 'UNVERIFIED'),
            'unsupported': (lambda i: i['evidence'][0].update(claim='outra alegação'), 'UNVERIFIED'),
            'missing_event': (lambda i: i.update(event_at=None), 'UNVERIFIED'),
            'rumor': (lambda i: i.update(kind='RUMOR'), 'UNVERIFIED'),
            'republished': (lambda i: i.update(event_at='2026-11-01T13:00:00-03:00'), 'UNVERIFIED'),
            'future_event': (lambda i: i.update(event_at='2026-12-08T13:00:00-03:00'), 'UNVERIFIED'),
            'sensitive_single_source': (lambda i: i.update(sensitive=True), 'UNVERIFIED'),
        }
        for name, (mutate, status) in cases.items():
            with self.subTest(name=name):
                data = fixture()
                mutate(data['radar']['items'][0])
                result = assess(data)
                self.assertEqual(result['radar'][0], {'id': 'item-1', 'status': status, 'recency': None})
                self.assertEqual(result['ranking'], [])
                self.assertEqual(result['gates']['draft_facts'], 'FAIL')

    def test_sensitive_claim_needs_independent_publisher(self):
        data = fixture()
        item = data['radar']['items'][0]
        item['sensitive'] = True
        second = {**item['evidence'][0], 'url': 'https://secondary.example/article', 'primary': False}
        item['evidence'].append(second)
        self.assertEqual(assess(data)['ranking'], [])
        second['independence_group'] = 'fixture-b'
        self.assertEqual(assess(data)['ranking'], ['item-1'])

    def test_evergreen_remains_out_of_ranking(self):
        data = fixture()
        data['radar']['items'][0]['kind'] = 'EVERGREEN'
        result = assess(data)
        self.assertEqual(result['radar'][0]['status'], 'EVERGREEN')
        self.assertEqual(result['gates']['draft_facts'], 'PASS')
        self.assertEqual(result['ranking'], [])

    def test_unavailable_lab_and_unverified_community(self):
        data = fixture()
        data['lab'] = {'status': 'BLOCKED', 'note': 'fixture: HTTP 403'}
        data['draft']['community'] = {'status': 'NOT_VERIFIED', 'name': 'Hipótese', 'note': 'Interface indisponível'}
        result = assess(data)
        self.assertEqual(result['editorial_status'], 'HOLD')
        self.assertEqual(result['gates']['lab'], 'BLOCKED')
        self.assertEqual(result['gates']['communities'], 'NOT_VERIFIED')
        self.assertTrue(result['experiments_without_observations'])

    def test_review_binds_draft_and_evidence(self):
        data = fixture()
        data['human_review'] = {'status': 'APPROVED', 'reviewer': 'fixture:reviewer', 'ref': 'fixture:review',
                                'reviewed_at': END, 'draft_sha256': draft_digest(data)}
        self.assertEqual(assess(data)['gates']['human_review'], 'PASS')
        data['radar']['items'][0]['evidence'][0]['excerpt'] = 'Evidência substituída'
        self.assertEqual(assess(data)['gates']['human_review'], 'FAIL')

    def test_policy_conflict_and_external_effect(self):
        data = fixture()
        data['policy_decisions'][0]['status'] = 'DECISION_REQUIRED'
        self.assertEqual(assess(data)['decisions_required'], ['funnel'])
        self.assertEqual(assess(data)['editorial_status'], 'HOLD')
        data['scheduling_executed'] = True
        self.assertEqual(assess(data)['gates']['publication_scheduling'], 'FAIL')

    def test_per_thousand_missing_and_zero(self):
        self.assertEqual(rate_per_thousand(4, 800), 5)
        self.assertEqual(rate_per_thousand(0, 800), 0)
        for args in ((None, 800), (4, None), (4, 0), (4, 800, False), (True, 800), (-1, 800)):
            self.assertIsNone(rate_per_thousand(*args))
        data = measured_fixture()
        data['observations'][0]['views'] = 0
        self.assertIsNone(assess(data)['observations'][0]['rates_per_thousand']['shares'])

    def test_duplicate_observations_and_checkpoint(self):
        data = measured_fixture()
        data['observations'].append(copy.deepcopy(data['observations'][0]))
        with self.assertRaisesRegex(ValueError, 'duplicada'):
            assess(data)
        data['observations'].pop()
        data['observations'][0]['checkpoint_hours'] = 6
        with self.assertRaisesRegex(ValueError, 'protocolo'):
            assess(data)

    def test_pair_comparison_and_repeated_order(self):
        data = measured_fixture(pairs=3)
        exp = EXPERIMENTS[0]
        result = assess(data)
        self.assertEqual(result['comparisons'][exp]['status'], 'DESCRIPTIVE')
        self.assertEqual(result['comparisons'][exp]['comparable_pairs'], 3)
        self.assertEqual(result['comparisons'][exp]['differences'][0]['b_minus_a_per_thousand']['shares'], 0)
        data['experiment_protocols'][0]['pairs'].pop(1)
        with self.assertRaisesRegex(ValueError, 'alternar'):
            assess(data)
        data = measured_fixture(pairs=2)
        self.assertEqual(assess(data)['comparisons'][exp]['status'], 'INCONCLUSIVE')

    def test_calculator_required_for_published_tool_experiment(self):
        data = measured_fixture()
        data['posts'][0]['experiment_id'] = EXPERIMENTS[-1]
        data['observations'].clear()
        self.assertEqual(assess(data)['gates']['external_calculator'], 'FAIL')

    def test_discovery_discards_old_and_unclassifiable_feed_items(self):
        raw = b'''<rss><channel>
            <item><title>AI agent</title><link>https://publisher.example/fresh</link>
            <pubDate>Mon, 07 Dec 2026 13:00:00 GMT</pubDate></item>
            <item><title>Old AI agent</title><link>https://publisher.example/old</link>
            <pubDate>Tue, 01 Dec 2026 13:00:00 GMT</pubDate></item>
            <item><title>AI agent with no date</title><link>https://publisher.example/nodate</link></item>
            <item><title>Other topic</title><link>https://publisher.example/other</link>
            <pubDate>Mon, 07 Dec 2026 13:00:00 GMT</pubDate></item>
            </channel></rss>'''
        end = datetime.fromisoformat(END)
        candidates, undated = parse_feed(raw, ['ai', 'agents'], end - timedelta(hours=48), end)
        self.assertEqual(len(candidates), 1)
        self.assertEqual(candidates[0]['status'], 'UNVERIFIED')
        self.assertEqual(undated, 1)


class CustodyTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.temp = Path(temp.name)
        self.stage_root = self.temp / 'stage'
        self.recovery_root = self.temp / 'restore'
        for path in (self.stage_root, self.recovery_root):
            path.mkdir(mode=0o700)
        self.data = fixture()

    def test_stage_readback_replay_revisions_and_restore(self):
        with ThreadPoolExecutor(max_workers=2) as executor:
            receipts = list(executor.map(lambda _: stage(self.stage_root, self.data, assess(self.data)), range(2)))
        self.assertEqual(sorted(r['idempotent'] for r in receipts), [False, True])
        first = receipts[0]
        self.assertEqual(receipts[1]['manifest_sha256'], first['manifest_sha256'])
        self.assertEqual(first['gates']['export'], 'PASS')
        self.assertEqual(first['gates']['persistence'], 'BLOCKED')
        original = Path(first['revision_path'])
        recovered = recover(original, self.recovery_root, first['manifest_sha256'])
        self.assertEqual(first['manifest_sha256'], recovered['manifest_sha256'])
        receipt = assess_readback(Path(recovered['recovered_path']), first['manifest_sha256'],
                                  'https://drive.google.com/file/d/fixture/view', END)
        self.assertEqual(receipt['gates']['persistence'], 'PASS')
        self.assertEqual(receipt['global'], 'PARTIAL')
        with self.assertRaisesRegex(CustodyError, 'não utilizado'):
            recover(original, self.recovery_root, first['manifest_sha256'])
        self.data['pending'].append('Alteração de exemplo.')
        with self.assertRaisesRegex(CustodyError, 'colisão de revisão'):
            stage(self.stage_root, self.data, assess(self.data))
        self.data['revision'] = 2
        second = stage(self.stage_root, self.data, assess(self.data))
        self.assertNotEqual(second['manifest_sha256'], first['manifest_sha256'])
        self.assertTrue(original.is_dir())
        corrupted = self.temp / 'corrupted'
        shutil.copytree(original, corrupted)
        (corrupted / 'delivery.md').write_text('adulterado')
        with self.assertRaisesRegex(CustodyError, 'hash do artefato divergente'):
            recover(corrupted, self.recovery_root, first['manifest_sha256'])
        with self.assertRaisesRegex(CustodyError, 'manifesto divergente'):
            recover(corrupted, self.recovery_root, '0' * 64)

    def test_render_failure_leaves_no_revision_and_retry_can_continue(self):
        with patch('custody.run_tool', side_effect=CustodyError('fixture: falha de storage/render')):
            with self.assertRaisesRegex(CustodyError, 'falha de storage'):
                stage(self.stage_root, self.data, assess(self.data))
        self.assertEqual(list(self.stage_root.iterdir()), [])
        result = stage(self.stage_root, self.data, assess(self.data))
        self.assertEqual(result['readback'], 'PASS')

    def test_partial_revision_and_storage_errors(self):
        incomplete = self.stage_root / f'{self.data["id"]}-2026-12-07-v1'
        incomplete.mkdir()
        with self.assertRaisesRegex(CustodyError, 'incompleta'):
            stage(self.stage_root, self.data, assess(self.data))
        with self.assertRaises(FileNotFoundError):
            stage(self.temp / 'missing', self.data, assess(self.data))
        self.stage_root.chmod(0o755)
        with self.assertRaisesRegex(CustodyError, 'acesso privado'):
            stage(self.stage_root, self.data, assess(self.data))

    def test_private_to_public_fails_before_writing(self):
        self.data.update(classification='PRIVATE', destination='PUBLIC')
        self.assertEqual(assess(self.data)['gates']['privacy'], 'FAIL')
        with self.assertRaisesRegex(CustodyError, 'política de destino'):
            stage(self.stage_root, self.data, assess(self.data))
        self.assertEqual(list(self.stage_root.iterdir()), [])

    def test_cli_exit_codes_and_duplicate_keys(self):
        input_file = self.temp / 'input.json'
        input_file.write_text(json.dumps(self.data), encoding='utf-8')
        with patch.object(sys, 'argv', ['editorial.py', 'check', str(input_file)]), redirect_stdout(io.StringIO()) as output:
            self.assertEqual(main(), 2)
        self.assertEqual(json.loads(output.getvalue())['global'], 'PARTIAL')
        input_file.write_text('{"mode":"LIVE","mode":"TEST"}', encoding='utf-8')
        with self.assertRaisesRegex(ValueError, 'duplicada'):
            load_json(input_file)
        with patch.object(sys, 'argv', ['editorial.py', 'check', str(input_file)]), redirect_stderr(io.StringIO()) as error:
            self.assertEqual(main(), 1)
        self.assertEqual(json.loads(error.getvalue())['global'], 'FAIL')

    def test_real_mode_requires_all_gates_after_verified_readback(self):
        data = fixture()
        # O modo LIVE exercita a promoção. Tudo nesta entrada permanece sintético.
        data['mode'] = 'LIVE'
        data['official_algorithm'] = {'status': 'N/A', 'note': 'Nenhuma alegação sobre algoritmo'}
        data['external_calculator'] = approved('https://publisher.example/calculator')
        data['human_review'] = {'status': 'APPROVED', 'reviewer': 'fixture:reviewer', 'ref': 'fixture:review',
                                'reviewed_at': END, 'draft_sha256': draft_digest(data)}
        for experiment in EXPERIMENTS:
            part = measured_fixture(pairs=3)
            protocol = part['experiment_protocols'][0]
            protocol['id'] = experiment
            protocol['pairs'] = [{key: f'{experiment}-{post_id}' for key, post_id in pair.items()}
                                 for pair in protocol['pairs']]
            data['experiment_protocols'].append(protocol)
            for post in part['posts']:
                data['posts'].append({**post, 'id': f'{experiment}-{post["id"]}', 'experiment_id': experiment})
            for metric in part['observations']:
                data['observations'].append({**metric, 'post_id': f'{experiment}-{metric["post_id"]}'})
        self.assertEqual(assess(data)['global'], 'PARTIAL')
        (self.temp / 'delivery.json').write_text(json.dumps(data), encoding='utf-8')
        with patch('editorial.verify', return_value={'readback': 'PASS'}):
            ref = 'https://drive.google.com/file/d/fixture/view'
            self.assertEqual(assess_readback(self.temp, '0' * 64, ref, END)['global'], 'PASS')
            data['human_review'] = {'status': 'PENDING'}
            (self.temp / 'delivery.json').write_text(json.dumps(data), encoding='utf-8')
            self.assertEqual(assess_readback(self.temp, '0' * 64, ref, END)['global'], 'PARTIAL')


if __name__ == '__main__':
    unittest.main()
