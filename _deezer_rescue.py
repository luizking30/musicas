# -*- coding: utf-8 -*-
import json, urllib.request, urllib.parse, time, unicodedata

def norm(s):
    return ''.join(c for c in unicodedata.normalize('NFD', s) if unicodedata.category(c) != 'Mn').lower().strip()

def get(url):
    for _ in range(3):
        try:
            req = urllib.request.Request(url, headers={'User-Agent':'Mozilla/5.0'})
            return json.load(urllib.request.urlopen(req, timeout=15))
        except Exception: time.sleep(2)
    return None

cands = []
for line in open('_fill2_missed.txt', encoding='utf-8', errors='replace'):
    line = line.strip()
    if '|' not in line or '(0novas)' in line: continue
    g, rest = line.split('|', 1)
    art = rest.split('->')[0]
    cands.append((g, art))
print(f'{len(cands)} candidatos')

added, still = 0, []
for g, art in cands:
    # tenta o nome; se falhar, tenta ultimas 2 palavras (artista colado no titulo)
    tries = [art] + [' '.join(art.split()[-2:])]
    ok = False
    for t in tries:
        if len(t) < 3: continue
        d = get(f'https://api.deezer.com/search/artist?q={urllib.parse.quote(t)}&limit=3')
        if not d or not d.get('data'): continue
        for hit in d['data']:
            if norm(hit['name']) == norm(t) or norm(t) in norm(hit['name']):
                top = get(f'https://api.deezer.com/artist/{hit["id"]}/top?limit=12')
                if not top: continue
                path = f'listas/{g}.txt'
                existing = {l.strip().lower() for l in open(path, encoding='utf-8')}
                new = []
                for tr in top.get('data', []):
                    l = f"{tr['title']} - {hit['name']}"
                    if l.lower() not in existing:
                        new.append(l); existing.add(l.lower())
                if new:
                    open(path,'a',encoding='utf-8').write('\n'.join(new)+'\n')
                    added += len(new)
                ok = True; break
        if ok: break
    if not ok: still.append(f'{g}|{art}')
    time.sleep(0.25)
print(f'RESCATE: +{added} musicas, {len(still)} ainda sem')
open('_rescue_missed.txt','w').write('\n'.join(still))
