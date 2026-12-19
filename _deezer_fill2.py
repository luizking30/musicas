# -*- coding: utf-8 -*-
import json, urllib.request, urllib.parse, time, os

rep = json.load(open('_thin.json'))
queue = [(g, a, c) for g, d in rep.items() for a, c in d['thin'].items()]
print(f'{len(queue)} artistas magros')

def get(url):
    for _ in range(3):
        try:
            req = urllib.request.Request(url, headers={'User-Agent':'Mozilla/5.0'})
            return json.load(urllib.request.urlopen(req, timeout=15))
        except Exception:
            time.sleep(2)
    return None

added, missed = 0, []
for i, (g, art, have) in enumerate(queue):
    need = 10 - have
    q = urllib.parse.quote(art)
    d = get(f'https://api.deezer.com/search/artist?q={q}&limit=1')
    if not d or not d.get('data'):
        missed.append(f'{g}|{art}'); continue
    aid = d['data'][0]['id']
    # confirma que o nome bate (evita artista errado)
    if d['data'][0]['name'].lower().strip() != art.lower().strip():
        # aceita se muito parecido
        if art.lower()[:6] not in d['data'][0]['name'].lower(): 
            missed.append(f'{g}|{art}->{d["data"][0]["name"]}'); continue
    t = get(f'https://api.deezer.com/artist/{aid}/top?limit={min(need+2,15)}')
    if not t or not t.get('data'):
        missed.append(f'{g}|{art}'); continue
    path = f'listas/{g}.txt'
    existing = {l.strip().lower() for l in open(path, encoding='utf-8')}
    new = []
    for tr in t['data']:
        line = f"{tr['title']} - {art}"
        if line.lower() not in existing:
            new.append(line); existing.add(line.lower())
        if len(new) >= need: break
    if new:
        with open(path, 'a', encoding='utf-8') as f:
            f.write('\n'.join(new) + '\n')
        added += len(new)
    else:
        missed.append(f'{g}|{art}(0novas)')
    if i % 20 == 0: print(f'{i}/{len(queue)} +{added}', flush=True)
    time.sleep(0.3)

print(f'FEITO: +{added} musicas, {len(missed)} sem resultado')
open('_fill2_missed.txt','w').write('\n'.join(missed))
