#!/usr/bin/env python3
"""Monthly freshness report for the catalog. Reads only: it changes no entry.

hecat (https://github.com/nodiscc/hecat, GPL-3.0, installed separately, not copied here) does the checking.
This file turns the JSON entries into the YAML hecat reads, runs it, and writes one report.
usage: freshness.py <repo root> <empty work folder> <report.md>     needs GITHUB_TOKEN (read) and hecat on the PATH
exit 0: nothing to look at. exit 1: there are findings. exit 2: a check did not finish.
"""
import json, re, shutil, subprocess, sys, tempfile, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import requests
import ruamel.yaml

REPO = re.compile(r'^https?://github\.com/([\w.\-]+)/([\w.\-]+?)(?:\.git)?/?$')
SITE = {'features', 'apps', 'orgs', 'marketplace', 'sponsors'}  # GitHub's own pages, not projects
# Clear signs of a dead page. Refusals (403, 429), slow answers and broken-off answers say nothing about the page.
DEAD = re.compile(r'^HTTP (404|410)$|NameResolutionError|CERTIFICATE_VERIFY_FAILED|ConnectTimeoutError|Connection refused')
NUMBER = re.compile(r'\d+(?:\.\d+)+')


def closed(e):
    return bool(e.get('retired')) or (e.get('maturity') or {}).get('project_status') == 'gone'


def collect(root):
    entries = {e['id']: e for e in (json.loads(p.read_text(encoding='utf-8')) for p in sorted((root / 'catalog/entries').glob('*.json')))}
    repos, pages = {}, {}
    for e in entries.values():
        for url in (e.get('links') or {}).values():
            m = REPO.match(url)
            if m and m[1].lower() not in SITE:
                repos.setdefault(f'{m[1]}/{m[2]}'.lower(), set()).add(e['id'])
            elif not closed(e):
                pages.setdefault(url, set()).add(e['id'])
    return entries, repos, pages


def project_facts(repos, work, group):
    """hecat's project facts step, asking GitHub about `group` projects at a time. Returns {repo: facts}; a repo hecat could not find has the value None."""
    folder = work / 'projects/software'
    folder.mkdir(parents=True)
    for k in repos:
        name = k.replace('/', '--')
        (folder / f'{name}.yml').write_text(f'name: {json.dumps(name)}\nsource_code_url: {json.dumps("https://github.com/" + k)}\n')
    (work / 'projects.yml').write_text(
        'steps:\n  - name: project facts\n    module: processors/software_metadata\n'
        f'    module_options:\n      source_directory: projects\n      batch_size_github: {group}\n      sleep_time: {5 if group > 1 else 1}\n')
    run = subprocess.run(['hecat', '--config', 'projects.yml'], cwd=work, capture_output=True, text=True, timeout=1800)
    lost = {l.split('github.com/')[1].strip().lower() for l in run.stdout.splitlines() if l.startswith('repository not found in search results: ')}
    yaml, facts = ruamel.yaml.YAML(typ='safe'), {}
    for k in repos:
        x = yaml.load((folder / f"{k.replace('/', '--')}.yml").read_text())
        if 'archived' in x:
            facts[k] = x
        elif k in lost:
            facts[k] = None
    return facts, run.stderr


def check_projects(repos, work):
    """One project that GitHub refuses to show makes hecat drop its whole group, so ask again for the rest one by one.
    A few organizations refuse requests from GitHub's shared machines; which ones differs from run to run."""
    facts, log = project_facts(repos, work / 'groups', 25)
    left = [k for k in repos if k not in facts]
    if left:
        again, more = project_facts(left, work / 'single', 1)
        facts.update(again)
        log += more
    return facts, log


def where_now(repo):
    """hecat says 'not found' for moved and gone projects alike. The web address tells them apart."""
    try:
        r = requests.get('https://github.com/' + repo, timeout=20)
    except requests.RequestException:
        return 'could not tell whether it moved or is gone'
    m = REPO.match(r.url)
    if r.status_code == 200 and m and f'{m[1]}/{m[2]}'.lower() != repo:
        return f'moved to {m[1]}/{m[2]}'
    if r.status_code == 200:
        return 'opens'
    return 'gone (404)' if r.status_code == 404 else 'could not tell whether it moved or is gone'


def check_group(urls):
    """hecat's page check on a few pages. It stops at a page whose answer breaks off, so go on after that page."""
    out = {}
    while urls:
        with tempfile.TemporaryDirectory() as t:
            d = Path(t)
            (d / 'pages').mkdir()
            for i, u in enumerate(urls):
                (d / 'pages' / f'{i:04}.yml').write_text(f'name: "{i}"\nurl: {json.dumps(u)}\n')
            (d / 'pages.yml').write_text(
                'steps:\n  - name: pages\n    module: processors/url_check\n    module_options:\n'
                '      source_directories: [pages]\n      check_keys: [url]\n')
            try:
                log = subprocess.run(['hecat', '--config', 'pages.yml'], cwd=d, capture_output=True, text=True, timeout=600).stderr
            except subprocess.TimeoutExpired as x:
                log = (x.stderr or b'').decode() + '\nthe page never finished'
        done = 0
        for m in re.finditer(r'url_check\.py: \[(\d+)/\d+\] (.*)', log):
            done = int(m[1])
            out[urls[done - 1]] = m[2][len(urls[done - 1]):].strip(' :')
        if done < len(urls):
            out[urls[done]] = 'stopped: ' + (log.strip().splitlines() or ['no output'])[-1][:200]
            done += 1
        urls = urls[done:]
    return out


def check_pages(urls):
    urls = sorted(urls)
    with ThreadPoolExecutor(8) as ex:
        parts = ex.map(check_group, [urls[i:i + 25] for i in range(0, len(urls), 25)])
    return {u: v for p in parts for u, v in p.items()}


def reason(v):
    for sign, words in (('HTTP ', v), ('NameResolution', 'the address no longer exists'), ('CERTIFICATE', 'its certificate is wrong'),
                        ('ConnectTimeout', 'no answer'), ('refused', 'refuses connections')):
        if sign in v:
            return words
    return v[:80]


def main():
    root, work, report = (Path(a).resolve() for a in sys.argv[1:4])
    known = json.loads((Path(__file__).parent / 'known.json').read_text(encoding='utf-8'))
    start = time.time()
    entries, repos, pages = collect(root)
    facts, log = check_projects(repos, work)
    refused = []
    for k in sorted(set(repos) - set(facts)):
        state = where_now(k)
        if state == 'opens':
            refused.append(k)
        elif 'could not tell' not in state:
            facts[k] = None
    unread = sorted(set(repos) - set(facts) - set(refused))
    archived, lost, behind, comparable = [], [], [], 0
    for k, ids in sorted(repos.items()):
        x = facts.get(k, {})
        for i in sorted(ids):
            status = (entries[i].get('maturity') or {}).get('project_status')
            if x is None and status != 'gone':
                lost.append((i, k, where_now(k)))
            elif x and x['archived'] and status != 'archived' and f'{i}: archived' not in known:
                archived.append((i, k, f'the entry says {status or "nothing"}'))
            ours, latest = NUMBER.search(str((entries[i].get('version') or {}).get('latest') or '')), NUMBER.search(str(((x or {}).get('current_release') or {}).get('tag') or ''))
            if ours and latest:
                comparable += 1
                behind += [i] if ours[0] != latest[0] else []
    first = check_pages(pages)
    bad = [u for u, v in first.items() if DEAD.search(v)]
    if bad:
        time.sleep(60)
    second = check_pages(bad)
    dead = [(i, u, reason(second[u])) for u in sorted(bad) if DEAD.search(second[u]) for i in sorted(pages[u])]
    unclear = sum(v not in ('HTTP 200', 'HTTP 206') for v in first.values()) - len({u for _, u, _ in dead})
    finished = not unread and len(refused) <= 20 and len(first) == len(pages)

    def table(title, rows, none):
        out = [f'## {title}: {len(rows)}', '']
        return out + (['| Entry | Address | What we saw |', '|---|---|---|'] + [f'| {a} | {b} | {c} |' for a, b, c in rows] if rows else [none]) + ['']
    lines = ['# Catalog freshness report', '', time.strftime('%Y-%m-%d %H:%M UTC', time.gmtime()) + '. Report only: no entry was changed.', '']
    if not finished:
        lines += [f'**This check did not finish.** {len(unread) + len(refused)} projects and {len(pages) - len(first)} pages have no answer.', '']
    lines += table('Projects now archived', archived, 'None.') + table('Projects not found', lost, 'None.') + table('Pages that no longer open', dead, 'None.')
    lines += ['## For information', '',
              f'- {len(behind)} of {comparable} versions that can be compared differ from the latest release. A builder looks versions up live, so these are not listed as faults.',
              f'- {unclear} pages could not be judged: they refuse robots, answer slowly or break off.',
              f'- {len(refused)} projects open in a browser but refuse to give their facts to this run' + (': ' + ', '.join(refused) if refused else '') + '.',
              f'- Checked: {len(entries)} entries, {len(facts)} GitHub projects, {len(first)} other pages, in {round((time.time() - start) / 60)} minutes.',
              '- Not seen by this check: prices, closing notices, and pages that open but now say something else.', '']
    report.write_text('\n'.join(lines), encoding='utf-8')
    if not finished:
        print(log[-3000:], file=sys.stderr)
        return 2
    return 1 if archived or lost or dead else 0


if __name__ == '__main__':
    sys.exit(main())
