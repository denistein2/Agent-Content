#!/usr/bin/env python3
"""Validação do contrato diário. Nenhuma chamada de publicação ou agendamento."""

import argparse
import hashlib
import json
import re
import sys
from datetime import datetime, timedelta
from pathlib import Path
from urllib.parse import urlsplit
from zoneinfo import ZoneInfo

from custody import CustodyError, recover, stage, verify

BRT = ZoneInfo('America/Sao_Paulo')
TOPICS = ('ai', 'chatgpt', 'agents', 'software', 'cloud', 'security', 'economy',
          'geopolitics', 'gta_vi', 'major_events')
REGIONS = ('BR', 'WORLD')
REQUIRED_DECISIONS = ('funnel', 'script_path', 'pilot_duration', 'observation_windows', 'threads_scope')
METRICS = ('shares', 'comments', 'saves', 'followers', 'link_requests', 'clicks',
           'qualified_leads', 'sales')
EXPERIMENTS = ('GL-20261202', 'GL-20261203', 'GL-20261204', 'GL-20261205')
STATES = ('PASS', 'FAIL', 'BLOCKED', 'NOT_VERIFIED', 'N/A')


def require(condition, message):
    if not condition:
        raise ValueError(message)


def nonempty(value):
    return isinstance(value, str) and bool(value.strip())


def nonnegative_int(value):
    return type(value) is int and 0 <= value <= 2**53 - 1


def timestamp(value, field):
    require(isinstance(value, str) and 'T' in value, f'{field}: data/hora ISO 8601 obrigatória')
    try:
        result = datetime.fromisoformat(value)
        require(result.utcoffset() is not None, '')
    except ValueError as exc:
        raise ValueError(f'{field}: data/hora ISO 8601 com fuso obrigatória') from exc
    return result


def url_host(value):
    if not nonempty(value) or re.search(r'\s', value):
        return None
    try:
        parsed = urlsplit(value)
        if parsed.scheme in ('http', 'https') and parsed.hostname and not parsed.username and not parsed.password:
            if '.' in parsed.hostname and parsed.port in (None, 80, 443):
                return parsed.hostname.removeprefix('www.')
    except ValueError:
        pass
    return None


def digest(value):
    data = json.dumps(value, sort_keys=True, ensure_ascii=False, allow_nan=False, separators=(',', ':'))
    return hashlib.sha256(data.encode()).hexdigest()


def combine(*states):
    return next((state for state in ('FAIL', 'BLOCKED', 'NOT_VERIFIED') if state in states), 'PASS')


def rate_per_thousand(events, views, same_scope=True):
    if same_scope and nonnegative_int(events) and nonnegative_int(views) and views > 0:
        return 1000 * events / views
    return None


def source_support(source, claim, start, end):
    host = url_host(source.get('url'))
    if not host or source.get('status') != 'READ':
        return None
    consulted = timestamp(source.get('consulted_at'), 'evidence.consulted_at')
    published = timestamp(source.get('published_at'), 'evidence.published_at')
    require(all(nonempty(source.get(key)) for key in ('title', 'publisher', 'independence_group')),
            'evidence: título, fonte e grupo de independência obrigatórios')
    require(type(source.get('primary')) is bool, 'evidence.primary: booleano obrigatório')
    if not start <= consulted <= end or published > consulted:
        return None
    if source.get('claim') != claim or not nonempty(source.get('excerpt')):
        return None
    return host, source['independence_group'], source['primary'], published


def classify_item(item, start, end):
    require(nonempty(item.get('claim')), 'items.claim: obrigatório')
    require(item.get('topic') in TOPICS and item.get('region') in REGIONS, 'items: tema ou região inválida')
    require(item.get('kind') in ('NEWS', 'EVERGREEN', 'RUMOR'), 'items.kind: inválido')
    require(type(item.get('sensitive')) is bool, 'items.sensitive: booleano obrigatório')
    sources = item['evidence']
    require(isinstance(sources, list), 'items.evidence: lista obrigatória')
    for source in sources:
        require(source.get('status') in ('READ', 'UNAVAILABLE'), 'evidence.status: inválido')
        if source['status'] == 'UNAVAILABLE':
            timestamp(source.get('consulted_at'), 'evidence.consulted_at')
            require(nonempty(source.get('error')), 'fonte indisponível exige motivo')
    if sources and all(source['status'] == 'UNAVAILABLE' for source in sources):
        return 'SOURCE_UNAVAILABLE', None
    support = [found for source in sources if (found := source_support(source, item['claim'], start, end))]
    sensitive = item['sensitive'] or item['topic'] in {'economy', 'geopolitics', 'security'}
    dates = (entry[3] for entry in support if not sensitive or entry[2])
    published = max(dates, default=None)
    if not published or item['kind'] == 'RUMOR':
        return 'UNVERIFIED', None
    if sensitive and (len({s[0] for s in support}) < 2 or len({s[1] for s in support}) < 2):
        return 'UNVERIFIED', None
    if item['kind'] == 'EVERGREEN':
        return 'EVERGREEN', None
    if item.get('event_at') is None:
        return 'UNVERIFIED', None
    occurred = timestamp(item['event_at'], 'items.event_at')
    if not (start <= occurred <= published <= end):
        return 'UNVERIFIED', None
    recency = round(10 * (occurred - start) / (end - start), 2)
    return 'VERIFIED_RECENT', recency


def indexed(items, field):
    require(isinstance(items, list), f'{field}: lista obrigatória')
    result = {}
    for item in items:
        key = item.get(field)
        require(nonempty(key) and key not in result, f'{field}: vazio ou duplicado')
        result[key] = item
    return result


def radar(data, end):
    hours = data['window_hours']
    require(type(hours) is int and 24 <= hours <= 48, 'window_hours: valor de 24 a 48')
    start = end - timedelta(hours=hours)
    items = indexed(data['items'], 'id')
    statuses = [{'id': key, 'status': status, 'recency': recency}
                for key, item in items.items() for status, recency in [classify_item(item, start, end)]]
    ranking = sorted((x for x in statuses if x['status'] == 'VERIFIED_RECENT'),
                     key=lambda x: (-x['recency'], x['id']))[:5]
    searched = {}
    for search in data['searches']:
        region, topic = search['region'], search['topic']
        require(region in REGIONS and topic in TOPICS, 'searches: tema ou região inválida')
        require(search['result'] in ('REVIEWED', 'NO_CONFIRMED_EVENT', 'UNAVAILABLE'), 'searches.result: inválido')
        require(url_host(search['url']) and nonempty(search['note']), 'searches: URL e evidência obrigatórias')
        queried = timestamp(search['consulted_at'], 'searches.consulted_at')
        if start <= queried <= end:
            searched.setdefault((region, topic), set()).add(search['result'])
    gaps = {f'{region}/{topic}': 'BLOCKED' if results else 'NOT_VERIFIED'
            for region in REGIONS for topic in TOPICS
            if not (results := searched.get((region, topic), set())) - {'UNAVAILABLE'}}
    for entry in statuses:
        if entry['status'] != 'VERIFIED_RECENT':
            continue
        item = items[entry['id']]
        require(searched.get((item['region'], item['topic']), set()) != {'NO_CONFIRMED_EVENT'},
                'busca sem evento contradiz notícia confirmada na mesma categoria e janela')

    def coverage(topics):
        return combine(*(state for label, state in gaps.items() if label.split('/')[1] in topics))

    return statuses, ranking, gaps, {'news_48h': coverage(TOPICS),
                                    'economy_geopolitics': coverage(('economy', 'geopolitics')),
                                    'gta_vi': coverage(('gta_vi',)),
                                    'ranking': 'PASS' if not gaps else 'NOT_VERIFIED'}


def evidence_gate(entry, end):
    state = entry.get('status')
    require(state in STATES and nonempty(entry.get('note')), 'gate declarado exige status e justificativa')
    if state == 'PASS':
        require(nonempty(entry.get('ref')), 'PASS exige referência de evidência')
        require(timestamp(entry.get('checked_at'), 'gate.checked_at') <= end, 'evidência no futuro')
    return state


def draft_digest(data):
    draft = data['draft']
    referenced = set(draft['claim_ids'])
    claims = sorted((item for item in data['radar']['items'] if item['id'] in referenced), key=lambda item: item['id'])
    return digest({'draft': draft, 'claims': claims})


def validate_threads(data, end, classifications):
    draft = data['draft']
    for field in ('text', 'subject', 'audience', 'comment_motivation'):
        require(nonempty(draft.get(field)), f'draft.{field}: obrigatório')
    for field in ('candidate_tag', 'trending_now_ref'):
        require(field in draft and (draft[field] is None or nonempty(draft[field])), f'draft.{field}: texto ou null')
    claims = draft['claim_ids']
    require(isinstance(claims, list) and all(nonempty(key) for key in claims), 'draft.claim_ids: lista de IDs')
    facts = 'FAIL' if any(classifications.get(key) not in ('VERIFIED_RECENT', 'EVERGREEN') for key in claims) else 'PASS'
    community = draft['community']
    status = community['status']
    require(status in ('VERIFIED', 'NOT_VERIFIED', 'N/A'), 'community.status: inválido')
    require(nonempty(community.get('note')), 'community.note: obrigatória')
    if status == 'VERIFIED':
        require(all(nonempty(community.get(field)) for field in ('name', 'official_interface_ref')),
                'comunidade verificada exige nome e referência da interface oficial')
        require(timestamp(community.get('checked_at'), 'community.checked_at') <= end, 'comunidade verificada no futuro')
    review = data['human_review']
    require(review['status'] in ('PENDING', 'REJECTED', 'APPROVED'), 'human_review.status: inválido')
    reviewed = 'NOT_VERIFIED'
    if review['status'] == 'REJECTED':
        reviewed = 'FAIL'
    if review['status'] == 'APPROVED':
        approved = (nonempty(review.get('ref')) and nonempty(review.get('reviewer'))
                    and timestamp(review.get('reviewed_at'), 'human_review.reviewed_at') <= end
                    and review.get('draft_sha256') == draft_digest(data))
        reviewed = 'PASS' if approved else 'FAIL'
    return {'draft_facts': facts, 'human_review': reviewed,
            'communities': 'PASS' if status == 'VERIFIED' else status}


def decisions_gate(data, end):
    entries = indexed(data['policy_decisions'], 'id')
    require(set(entries) <= set(REQUIRED_DECISIONS), 'policy_decisions: ID desconhecido')
    missing = []
    for key in REQUIRED_DECISIONS:
        decision = entries.get(key, {})
        status = decision.get('status')
        require(status in (None, 'DECISION_REQUIRED', 'APPROVED'), 'policy_decisions.status: inválido')
        if (status != 'APPROVED' or not all(nonempty(decision.get(field))
                                           for field in ('authority', 'approval_ref', 'value'))):
            missing.append(key)
        else:
            require(timestamp(decision.get('approved_at'), 'policy_decisions.approved_at') <= end,
                    'decisão canônica no futuro')
    return ('BLOCKED' if missing else 'PASS'), missing


def observations(data, end):
    posts = indexed(data['posts'], 'id')
    for post in posts.values():
        require(post['status'] in ('PLANNED', 'PUBLISHED'), 'posts.status: inválido')
        require(post['experiment_id'] in EXPERIMENTS, 'posts.experiment_id: desconhecido')
        if post['status'] == 'PUBLISHED':
            require(url_host(post.get('url')) and nonempty(post.get('record_ref')), 'post publicado exige URL e referência')
            require(timestamp(post.get('published_at'), 'posts.published_at') <= end, 'publicação no futuro')
        else:
            require(not post.get('url') and not post.get('published_at'), 'post planejado com dados de publicação')
    lab = evidence_gate(data['lab'], end)
    if lab == 'PASS':
        require(set(data['lab']['tabs_read']) == {'IDEIAS', 'TESTES', 'CALENDARIO 14D'}, 'Lab: abas obrigatórias')
    protocols = indexed(data['experiment_protocols'], 'id')
    require(set(protocols) <= set(EXPERIMENTS), 'experiment_protocols: ID desconhecido')
    for protocol in protocols.values():
        require(nonempty(protocol.get('approval_ref')) and isinstance(protocol.get('checkpoints_hours'), list),
                'protocolo exige aprovação e lista de checkpoints')
        require(len(protocol['checkpoints_hours']) > 0 and all(type(h) is int and h > 0 for h in protocol['checkpoints_hours']),
                'checkpoint: hora inteira positiva')
        require(len(set(protocol['checkpoints_hours'])) == len(protocol['checkpoints_hours']), 'checkpoints duplicados')
        require(nonnegative_int(protocol.get('tolerance_minutes')), 'protocolo exige tolerância aprovada')
    seen = set()
    rows = []
    for observation in data['observations']:
        post_id = observation['post_id']
        post = posts.get(post_id, {})
        require(post.get('status') == 'PUBLISHED', 'observação exige post publicado com evidência')
        checkpoint = observation['checkpoint_hours']
        protocol = protocols.get(post['experiment_id'], {})
        require(type(checkpoint) is int and checkpoint in protocol.get('checkpoints_hours', []),
                'checkpoint sem protocolo aprovado')
        pair = (post_id, checkpoint)
        require(pair not in seen, 'observação duplicada por post e checkpoint')
        seen.add(pair)
        observed = timestamp(observation.get('observed_at'), 'observations.observed_at')
        age = observed - timestamp(post['published_at'], 'posts.published_at')
        require(timedelta(0) <= age and observed <= end and
                abs(age.total_seconds() / 60 - checkpoint * 60) <= protocol['tolerance_minutes'], 'observação fora do checkpoint')
        require(nonempty(observation.get('ref')), 'observação exige referência da fonte')
        views = observation['views']
        scope = observation['scope']
        events = observation['events']
        require(scope in ('POST', 'ACCOUNT') and (views is None or nonnegative_int(views)), 'observação: escopo ou visualizações inválidas')
        require(set(events) <= set(METRICS), 'observação: métrica desconhecida')
        require(all(v is None or nonnegative_int(v) for v in events.values()), 'contagens devem ser inteiras ou null')
        if events.get('sales', 0):
            require(nonempty(observation.get('sales_attribution_ref')), 'vendas exigem referência de atribuição')
        rates = {metric: rate_per_thousand(events.get(metric), views, scope == 'POST') for metric in METRICS}
        rows.append({'post_id': post_id, 'checkpoint_hours': checkpoint, 'rates_per_thousand': rates})
    gaps = sorted(set(EXPERIMENTS) - {posts[row['post_id']]['experiment_id'] for row in rows})
    return lab, 'NOT_VERIFIED' if gaps or any(None in r['rates_per_thousand'].values() for r in rows) else 'PASS', rows, gaps


def compare_pairs(data, rows):
    """Compara pares na mesma idade usando o protocolo aprovado de cada teste."""
    posts = {post['id']: post for post in data['posts']}
    observed = {(row['post_id'], row['checkpoint_hours']): row['rates_per_thousand'] for row in rows}
    comparisons = {}
    for protocol in data['experiment_protocols']:
        pairs = protocol.get('pairs', [])
        if not pairs:
            continue
        checkpoint = protocol.get('comparison_checkpoint_hours')
        require(checkpoint in protocol['checkpoints_hours'], 'comparação fora do protocolo')
        require(nonempty(protocol.get('variable')), 'comparação exige variável única')
        verified = []
        previous_order = None
        visited = set()
        last_pair_end = None
        for pair in pairs:
            keys = (pair['a'], pair['b'])
            require(len(set(keys)) == 2 and not visited.intersection(keys), 'post repetido em pares')
            visited.update(keys)
            a, b = (posts.get(key, {}) for key in keys)
            require(all(post.get('experiment_id') == protocol['id'] and post.get('status') == 'PUBLISHED'
                        for post in (a, b)), 'par exige dois posts publicados do mesmo experimento')
            require(a.get('variant') == 'A' and b.get('variant') == 'B', 'par exige variantes A e B')
            require(nonempty(a.get('controls_ref')) and a['controls_ref'] == b.get('controls_ref'),
                    'par exige referência comum de controles e comparabilidade')
            times = [timestamp(post['published_at'], 'posts.published_at') for post in (a, b)]
            order = times[0] < times[1]
            require(times[0] != times[1] and order != previous_order and
                    (last_pair_end is None or min(times) > last_pair_end), 'pares devem alternar ordem em blocos cronológicos')
            previous_order, last_pair_end = order, max(times)
            rates = [observed.get((key, checkpoint)) for key in keys]
            if all(rate is not None for rate in rates):
                verified.append({'a': keys[0], 'b': keys[1], 'b_minus_a_per_thousand': {
                    metric: None if None in (rates[0][metric], rates[1][metric]) else
                    rates[1][metric] - rates[0][metric] for metric in METRICS}})
        comparisons[protocol['id']] = {'comparable_pairs': len(verified),
                                       'status': 'DESCRIPTIVE' if len(verified) >= 3 else 'INCONCLUSIVE',
                                       'differences': verified if len(verified) >= 3 else []}
    return comparisons


def assess(data):
    require(data.get('schema_version') == 1 and type(data['schema_version']) is int, 'schema_version: somente 1')
    require(isinstance(data.get('id'), str) and re.fullmatch(r'[A-Z0-9][A-Z0-9_-]{2,63}', data['id']), 'id editorial inválido')
    require(type(data.get('revision')) is int and 1 <= data['revision'] <= 999999, 'revision: inteiro de 1 a 999999')
    end = timestamp(data.get('created_at'), 'created_at')
    require(data.get('timezone') == BRT.key and end.utcoffset() == end.astimezone(BRT).utcoffset(), 'usar hora local America/Sao_Paulo')
    require(data.get('mode') in ('LIVE', 'TEST'), 'mode: LIVE ou TEST')
    require(data.get('classification') in ('PRIVATE', 'SANITIZED'), 'classification: obrigatória')
    for field in ('hypotheses', 'pending', 'next_steps', 'run_refs'):
        require(isinstance(data[field], list) and all(nonempty(x) for x in data[field]), f'{field}: lista de textos')
    require(bool(data['run_refs']), 'run_refs: referência de execução obrigatória')
    require(data.get('destination') in ('PRIVATE', 'PUBLIC'), 'destination: PRIVATE ou PUBLIC')
    require(type(data.get('publication_executed')) is bool and type(data.get('scheduling_executed')) is bool,
            'flags de publicação e agendamento obrigatórios')
    statuses, ranking, gaps, gates = radar(data['radar'], end)
    gates.update(validate_threads(data, end, {x['id']: x['status'] for x in statuses}))
    gates['policy'], unresolved = decisions_gate(data, end)
    gates['lab'], gates['metrics'], rows, experiments_missing = observations(data, end)
    comparisons = compare_pairs(data, rows)
    missing_comparisons = [key for key in EXPERIMENTS if comparisons.get(key, {}).get('status') != 'DESCRIPTIVE']
    gates['experiment_comparison'] = 'NOT_VERIFIED' if missing_comparisons else 'PASS'
    calculator = data['external_calculator']
    gates['external_calculator'] = evidence_gate(calculator, end)
    if gates['external_calculator'] == 'PASS':
        require(url_host(calculator['ref']), 'calculadora exige URL e evidência de funcionamento')
    elif any(post['experiment_id'] == 'GL-20261205' and post['status'] == 'PUBLISHED' for post in data['posts']):
        gates['external_calculator'] = 'FAIL'
    algorithm = data['official_algorithm']
    gates['official_algorithm'] = evidence_gate(algorithm, end)
    if gates['official_algorithm'] == 'PASS':
        require(url_host(algorithm['ref']) in ('about.fb.com', 'transparency.meta.com', 'creators.instagram.com',
                                                'developers.facebook.com'), 'algoritmo exige fonte oficial Meta')
        require(timestamp(algorithm.get('published_at'), 'official_algorithm.published_at') <= end, 'algoritmo publicado no futuro')
    gates['microbenchmark'] = evidence_gate(data['microbenchmark'], end)
    gates['privacy'] = 'PASS' if data['destination'] == 'PRIVATE' else 'FAIL'
    gates['publication_scheduling'] = 'FAIL' if data['publication_executed'] or data['scheduling_executed'] else 'N/A'
    gates['export'] = 'NOT_VERIFIED'
    gates['persistence'] = 'BLOCKED'
    critical = ('news_48h', 'draft_facts', 'policy', 'privacy', 'communities')
    ready = (all(gates[key] == 'PASS' for key in critical if key != 'communities')
             and gates['communities'] in ('PASS', 'N/A') and gates['human_review'] != 'FAIL')
    failed = 'FAIL' in gates.values()
    return {'global': 'FAIL' if failed else 'PARTIAL',
            'editorial_status': 'READY_FOR_HUMAN_REVIEW' if ready and not failed else 'HOLD',
            'gates': gates, 'missing_searches': gaps, 'decisions_required': unresolved,
            'experiments_without_observations': experiments_missing, 'radar': statuses,
            'ranking': [item['id'] for item in ranking], 'ranking_open_slots': 5 - len(ranking),
            'observations': rows, 'missing_comparisons': missing_comparisons, 'comparisons': comparisons,
            'custody_status': 'NÃO SALVO',
            'mode': data['mode']}


def load_json(path):
    def unique(pairs):
        result = {}
        for key, value in pairs:
            require(key not in result, f'chave JSON duplicada: {key}')
            result[key] = value
        return result

    data = json.loads(path.read_text(encoding='utf-8'), object_pairs_hook=unique)
    require(isinstance(data, dict), 'a entrega deve ser um objeto JSON')
    return data


def assess_readback(revision, manifest_hash, provider_ref, downloaded_at):
    """Avalia a revisão lida do destino, com procedência atestada pelo operador."""
    require(isinstance(provider_ref, str) and
            re.fullmatch(r'https://drive\.google\.com/file/d/[A-Za-z0-9_-]+/view', provider_ref),
            'informe a URL direta do objeto privado lido do Drive')
    read_at = timestamp(downloaded_at, 'downloaded_at')
    require(read_at <= datetime.now(BRT), 'data de leitura no futuro')
    proof = verify(revision, manifest_hash)
    data = load_json(revision / 'delivery.json')
    require(read_at >= timestamp(data['created_at'], 'created_at'), 'leitura anterior à entrega')
    result = assess(data)
    require(result['global'] != 'FAIL', 'revisão viola o contrato diário')
    result['gates'].update(export='PASS', persistence='PASS')
    result['custody_status'] = 'LEITURA VERIFICADA'
    required = {name: state for name, state in result['gates'].items()
                if name not in {'communities', 'official_algorithm', 'microbenchmark', 'publication_scheduling'}}
    optional_failures = any(result['gates'][name] not in ('PASS', 'N/A') for name in result['gates'] if name not in required)
    if data['mode'] == 'LIVE' and not optional_failures and all(state == 'PASS' for state in required.values()):
        result['global'] = 'PASS'
    return {**result, **proof, 'provider_ref': provider_ref, 'downloaded_at': read_at.astimezone(BRT).isoformat()}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest='command', required=True)
    for command in ('check', 'stage'):
        subparser = commands.add_parser(command)
        subparser.add_argument('input', type=Path)
        if command == 'stage':
            subparser.add_argument('protected_root', type=Path)
    recovery = commands.add_parser('recover')
    recovery.add_argument('revision', type=Path)
    recovery.add_argument('protected_root', type=Path)
    recovery.add_argument('--expected-manifest-sha256', required=True)
    readback = commands.add_parser('check-readback')
    readback.add_argument('revision', type=Path, help='revisão extraída do download independente')
    readback.add_argument('--expected-manifest-sha256', required=True)
    readback.add_argument('--provider-ref', required=True)
    readback.add_argument('--downloaded-at', required=True)
    args = parser.parse_args()
    try:
        if args.command == 'recover':
            result = recover(args.revision, args.protected_root, args.expected_manifest_sha256)
        elif args.command == 'check-readback':
            result = assess_readback(args.revision, args.expected_manifest_sha256, args.provider_ref, args.downloaded_at)
        else:
            data = load_json(args.input)
            result = assess(data)
            if args.command == 'stage':
                require(result['global'] != 'FAIL', 'gates falharam: ' + ', '.join(k for k, v in result['gates'].items() if v == 'FAIL'))
                result = stage(args.protected_root, data, result)
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return {'PASS': 0, 'PARTIAL': 2, 'FAIL': 1}.get(result.get('global'), 0)
    except (ValueError, AttributeError, KeyError, TypeError, UnicodeError, OSError, CustodyError) as error:
        message = str(error) if isinstance(error, (ValueError, CustodyError)) else type(error).__name__
        print(json.dumps({'global': 'FAIL', 'error': message}, ensure_ascii=False), file=sys.stderr)
        return 1


if __name__ == '__main__':
    sys.exit(main())
