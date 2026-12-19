import os, re, json, time, unicodedata, urllib.request, urllib.parse

def norm(s):
    return ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if unicodedata.category(c) != 'Mn').strip()

def get(url):
    req = urllib.request.Request(url, headers={'User-Agent':'Mozilla/5.0'})
    return json.load(urllib.request.urlopen(req, timeout=15))

SPLIT = re.compile(r'\s+(?:e|and|ft\.?|feat\.?|part\.?|x|vs|with|,|&)\s+', re.I)
lists = [f for f in os.listdir('listas') if f.endswith('.txt') and not f.startswith(('_','videos-','lanc-')) and f != 'falhas.txt']

cnt, orig = {}, {}
allarts = set()
for f in lists:
    g = f[:-4]
    for l in open('listas/'+f, encoding='utf-8'):
        l = l.strip()
        if ' - ' not in l: continue
        a = l.split(' - ')[-1].strip()
        cnt[(g, norm(a))] = cnt.get((g, norm(a)), 0) + 1
        orig.setdefault((g, norm(a)), a)
        allarts.add(norm(a))

existing_titles = {}
for f in lists:
    g = f[:-4]
    for l in open('listas/'+f, encoding='utf-8'):
        l = l.strip()
        if ' - ' not in l: continue
        t, a = l.rsplit(' - ', 1)
        existing_titles.setdefault((g, norm(a)), set()).add(norm(t))

fila = []
for (g, anorm), c in cnt.items():
    if c >= 10 or not anorm or any(ch in anorm for ch in '�?'): continue
    parts = [p for p in SPLIT.split(anorm) if p]
    if len(parts) > 1 and sum(1 for p in parts if p in allarts) >= 2: continue
    fila.append((g, orig[(g,anorm)], 10 - c, c))
fila.sort(key=lambda r: -r[3])
print('artistas a completar:', len(fila), flush=True)

out = {}
sem_deezer = []
for i, (g, art, need, have) in enumerate(fila):
    if i % 100 == 0: print(f'{i}/{len(fila)}...', flush=True)
    try:
        q = urllib.parse.quote(art)
        r = get(f'https://api.deezer.com/search/artist?q={q}')
        data = r.get('data') or []
        pick = None
        for a in data[:4]:
            an = norm(a.get('name',''))
            if an == norm(art) or an.startswith(norm(art)) or norm(art).startswith(an):
                pick = a; break
        if not pick and data: pick = data[0]
        if not pick:
            sem_deezer.append((g,art)); time.sleep(0.15); continue
        top = get(f"https://api.deezer.com/artist/{pick['id']}/top?limit={min(15, need+4)}")
        seen = existing_titles.get((g, norm(art)), set())
        got = []
        for t in top.get('data', []):
            title = t['title'].strip()
            if norm(title) in seen: continue
            got.append(title); seen.add(norm(title))
            if len(got) >= need: break
        if got:
            out[(g, orig[(g,norm(art))])] = got
        else:
            sem_deezer.append((g,art))
    except Exception:
        sem_deezer.append((g,art))
    time.sleep(0.15)

tot = 0
for f in lists:
    g = f[:-4]
    new = []
    for (gg, art), titles in out.items():
        if gg == g:
            for t in titles: new.append(f'{t} - {art}')
    if new:
        with open('listas/'+f, 'a', encoding='utf-8') as fh:
            fh.write('\n' + '\n'.join(new) + '\n')
        for l in new:
            a = l.split(' - ')[-1]
            os.makedirs(f'mp3/{g}/{a}', exist_ok=True)
        tot += len(new)
        print(f'{g}: +{len(new)}', flush=True)
print('TOTAL musicas novas:', tot)
with open('listas/_sem_deezer.txt','w',encoding='utf-8') as fh:
    for g,a in sem_deezer: fh.write(f'{g}\t{a}\n')
print('sem deezer:', len(sem_deezer))
