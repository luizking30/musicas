import os, json, time, unicodedata, urllib.request, urllib.parse

def norm(s):
    return ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if unicodedata.category(c) != 'Mn').strip()

def get(url):
    req = urllib.request.Request(url, headers={'User-Agent':'Mozilla/5.0'})
    return json.load(urllib.request.urlopen(req, timeout=15))

# titulos existentes por (genero, artista)
existing = {}
if os.path.isdir('listas'):
    for f in os.listdir('listas'):
        if not f.endswith('.txt') or f.startswith('_') or f == 'falhas.txt': continue
        g = f[:-4]
        for l in open('listas/'+f, encoding='utf-8', errors='replace'):
            l = l.strip()
            if ' - ' not in l: continue
            t, a = l.rsplit(' - ', 1)
            existing.setdefault((g, norm(a)), set()).add(norm(t))

fila = [l.strip().split('\t') for l in open('_fila_artistas.txt', encoding='utf-8') if l.strip()]
print('artistas na fila:', len(fila), flush=True)

out = {}
falha = []
for i, (g, art, need) in enumerate(fila):
    need = int(need)
    if i % 20 == 0: print(f'{i}/{len(fila)}...', flush=True)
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
            falha.append((g,art)); continue
        top = get(f"https://api.deezer.com/artist/{pick['id']}/top?limit={need+4}")
        seen = existing.setdefault((g, norm(art)), set())
        got = []
        for t in top.get('data', []):
            title = t['title'].strip()
            if norm(title) in seen: continue
            got.append(title); seen.add(norm(title))
            if len(got) >= need: break
        if got: out[(g,art)] = got
        else: falha.append((g,art))
    except Exception as e:
        falha.append((g,art))
    time.sleep(0.2)

tot = 0
for (g, art), titles in out.items():
    path = f'listas/{g}.txt'
    mode = 'a' if os.path.exists(path) else 'w'
    with open(path, mode, encoding='utf-8') as fh:
        fh.write('\n'.join(f'{t} - {art}' for t in titles) + '\n')
    for base in ('mp3','videos'):
        os.makedirs(f'{base}/{g}/{art}', exist_ok=True)
    tot += len(titles)
print('TOTAL musicas novas:', tot)
print('sem deezer/falha:', len(falha))
for g,a in falha: print('  ', g, '|', a)
