#!/usr/bin/env python3
"""Lê feeds editoriais em busca de candidatos recentes. Cada candidato exige revisão da fonte original."""

import argparse
import json
import re
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta
from email.utils import parsedate_to_datetime
from urllib.error import URLError
from urllib.request import Request, urlopen
from xml.etree import ElementTree

from editorial import BRT, url_host

SOURCES = (
    ('OpenAI', 'WORLD', ('ai', 'chatgpt', 'agents'), 'https://openai.com/news/rss.xml'),
    ('AWS', 'WORLD', ('ai', 'cloud', 'agents'), 'https://aws.amazon.com/blogs/aws/feed/'),
    ('GitHub', 'WORLD', ('software', 'ai', 'security'), 'https://github.blog/feed/'),
    ('CISA', 'WORLD', ('security',), 'https://www.cisa.gov/cybersecurity-advisories/all.xml'),
    ('Bureau of Labor Statistics', 'WORLD', ('economy',), 'https://www.bls.gov/feed/bls_latest.rss'),
    ('ONU', 'WORLD', ('geopolitics', 'major_events'), 'https://news.un.org/feed/subscribe/en/news/all/rss.xml'),
    ('Rockstar Games', 'WORLD', ('gta_vi',), 'https://www.rockstargames.com/newswire/rss'),
    ('Agência Brasil · Geral', 'BR', ('major_events',), 'https://agenciabrasil.ebc.com.br/rss/ultimasnoticias/feed.xml'),
    ('Agência Brasil · Economia', 'BR', ('economy',), 'https://agenciabrasil.ebc.com.br/rss/economia/feed.xml'),
    ('Agência Brasil · Política', 'BR', ('geopolitics',), 'https://agenciabrasil.ebc.com.br/rss/politica/feed.xml'),
    ('Canaltech', 'BR', ('ai', 'chatgpt', 'agents', 'software', 'cloud', 'security', 'gta_vi'), 'https://canaltech.com.br/rss/'),
)
KEYWORDS = {
    'ai': r'\b(ai|ia|llm|modelos? de linguagem|artificial intelligence|inteligência artificial)\b',
    'chatgpt': r'\b(chatgpt|gpt[-\d])\b',
    'agents': r'\b(agents?|agentes?|agentic)\b',
    'software': r'\b(software|linux|windows|android|apple|apps?|github|release)\b',
    'cloud': r'\b(cloud|nuvem|aws|azure|google cloud)\b',
    'security': r'\b(segurança|security|vulnerability|vulnerabilidade|malware|cve|ransomware)\b',
    'gta_vi': r'\b(gta\s*(?:vi|6)|grand theft auto\s*(?:vi|6))\b',
}
MAX_BYTES = 4_000_000


def parse_publication(value):
    try:
        return datetime.fromisoformat(value)
    except ValueError:
        return parsedate_to_datetime(value)


def parse_feed(raw, topics, start, end):
    root = ElementTree.fromstring(raw)
    for node in root.iter():
        node.tag = node.tag.rsplit('}', 1)[-1]
    if root.tag not in ('rss', 'feed', 'RDF'):
        raise ValueError('resposta não reconhecida como feed RSS/Atom')
    candidates = []
    undated = 0
    for item in [*root.findall('.//item'), *root.findall('entry')]:
        title = item.findtext('title', '').strip()
        link = next((entry for entry in item.findall('link') if entry.get('rel', 'alternate') == 'alternate'), None)
        url = '' if link is None else link.get('href') or (link.text or '').strip()
        publication = item.findtext('pubDate') or item.findtext('published') or item.findtext('date')
        try:
            published = parse_publication(publication or '')
            if published.utcoffset() is None:
                raise ValueError('publicação sem fuso')
        except (TypeError, ValueError, OverflowError):
            undated += 1
            continue
        description = item.findtext('description') or item.findtext('summary') or ''
        matched = [topic for topic in topics if topic not in KEYWORDS or
                   re.search(KEYWORDS[topic], f'{title} {description}', re.IGNORECASE)]
        if matched and title and url_host(url) and start <= published <= end:
            candidates.append({'url': url, 'title': title, 'published_at': published.isoformat(),
                               'topics': matched, 'status': 'UNVERIFIED'})
    return candidates, undated


def consult(source, start, end):
    publisher, region, topics, url = source
    consulted = datetime.now(BRT)
    result = {'publisher': publisher, 'region': region, 'topics': topics, 'url': url,
              'consulted_at': consulted.isoformat()}
    try:
        with urlopen(Request(url, headers={'User-Agent': 'Agent-Content/1.0 (editorial feed reader)'}), timeout=12) as response:
            raw = response.read(MAX_BYTES + 1)
        if len(raw) > MAX_BYTES:
            raise ValueError('feed acima do limite de leitura')
        candidates, undated = parse_feed(raw, topics, start, end)
        return {**result, 'result': 'CANDIDATES_REQUIRE_REVIEW', 'undated': undated, 'candidates': candidates}
    except (URLError, OSError, ValueError, ElementTree.ParseError) as exc:
        return {**result, 'result': 'UNAVAILABLE', 'error': str(exc), 'candidates': []}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--hours', type=int, choices=range(24, 49), default=48, metavar='24..48')
    args = parser.parse_args()
    end = datetime.now(BRT)
    start = end - timedelta(hours=args.hours)
    with ThreadPoolExecutor(max_workers=6) as executor:
        results = list(executor.map(lambda source: consult(source, start, end), SOURCES))
    print(json.dumps({'start': start.isoformat(), 'end': end.isoformat(), 'searches': results},
                     ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
