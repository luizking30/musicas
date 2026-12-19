# -*- coding: utf-8 -*-
import os, re, json, collections, urllib.request, urllib.parse, time, unicodedata

def norm(s):
    return ''.join(c for c in unicodedata.normalize('NFD', s) if unicodedata.category(c) != 'Mn').lower().strip()

def fix(s):
    try:
        if '\ufffd' in s or re.search(r'[ÃÂ][\x80-\xbf]', s):
            return s.encode('cp1252', errors='ignore').decode('utf-8', errors='replace')
    except Exception: pass
    return s

def get(url):
    for _ in range(3):
        try:
            r = urllib.request.Request(url, headers={'User-Agent':'Mozilla/5.0'})
            return json.load(urllib.request.urlopen(r, timeout=15))
        except Exception: time.sleep(2)
    return None

files = [f for f in os.listdir('listas') if f.startswith('videos-') and f.endswith('.txt') and f != 'videos-estaticos.txt']
added_total = 0
for fn in sorted(files):
    g = fn[7:-4]
    path = f'listas/{fn}'
    lines = [fix(l.strip()) for l in open(path, encoding='utf-8', errors='replace')]
    out, seen = [], set()
    cnt = collections.Counter()
    for l in lines:
        if not l or ' - ' not in l: continue
        song, art = l.rsplit(' - ', 1)
        art = re.sub(r'\s*\?\s*\w.*$', '', art).strip()
        k = (song.lower(), art.lower())
        if k in seen: continue
        seen.add(k); out.append(f'{song} - {art}')
        if not any(s in art.lower() for s in [' e ',' & ',' feat',' ft.',' x ',' part',',',';']):
            cnt[art] += 1
    if out != lines:
        open(path, 'w', encoding='utf-8').write('\n'.join(out) + '\n')
    # artistas de video com menos de 8 clipes -> completa ate 12
    thin = {a: c for a, c in cnt.items() if c < 8}
    if not thin: continue
    added = 0
    for art, have in thin.items():
        d = get(f'https://api.deezer.com/search/artist?q={urllib.parse.quote(art)}&limit=2')
        if not d or not d.get('data'): continue
        hit = next((h for h in d['data'] if norm(h['name']) == norm(art) or norm(art) in norm(h['name'])), None)
        if not hit: continue
        top = get(f'https://api.deezer.com/artist/{hit["id"]}/top?limit=12')
        if not top: continue
        exist = {l.strip().lower() for l in out}
        for tr in top.get('data', []):
            nl = f"{tr['title']} - {hit['name']}"
            if nl.lower() not in exist:
                out.append(nl); exist.add(nl.lower()); added += 1
            if len([x for x in out if x.rsplit(' - ',1)[1].strip()==hit['name']]) >= 12: break
        time.sleep(0.25)
    if added:
        open(path, 'w', encoding='utf-8').write('\n'.join(out) + '\n')
    added_total += added
    print(f'{g}: {len(out)} linhas (+{added})', flush=True)
print(f'FEITO: +{added_total} videos')
