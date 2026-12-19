# -*- coding: utf-8 -*-
import os, re, json, collections, urllib.request, time

def fix_mojibake(s):
    # corrige utf8 lido como cp1252/latin1
    try:
        if '�' in s or re.search(r'[ÃÂ][\x80-\xbf]', s):
            return s.encode('cp1252', errors='ignore').decode('utf-8', errors='replace')
    except Exception: pass
    return s

def is_bad_artist(a):
    if not a or len(a) < 2: return True
    if re.search(r'[\?\ufffd]', a): return True                      # tags "? intl" ou mojibake nao resolvido
    if re.match(r'^[A-Z][a-z]+ [A-Z][a-z]+.*(\u2013|\u2014|-) ', a) and len(a.split())>4: pass
    return False

GENRES = [f[:-4] for f in os.listdir('listas') if f.endswith('.txt')
          and not f.startswith(('_','videos-','lanc-')) and f != 'falhas.txt']

report = {}
for g in GENRES:
    path = f'listas/{g}.txt'
    lines = [l.rstrip('\n') for l in open(path, encoding='utf-8', errors='replace')]
    out, seen = [], {}
    for l in lines:
        l = fix_mojibake(l.strip())
        if not l or ' - ' not in l: continue
        song, art = l.rsplit(' - ', 1)
        art = re.sub(r'\s*\?\s*(intl|samba.*|rock-br|samba rock)\s*$', '', art).strip()
        if is_bad_artist(art): continue
        key = (song.strip().lower(), art.lower())
        if key in seen:
            # unifica capitalizacao: mantem a primeira forma
            continue
        seen[key] = True
        out.append(f'{song.strip()} - {art}')
    out.sort(key=str.lower)
    if out != lines:
        open(path, 'w', encoding='utf-8').write('\n'.join(out) + '\n')
    # coleta magros solo
    cnt = collections.Counter()
    for l in out:
        art = l.rsplit(' - ',1)[1].strip()
        if any(s in art.lower() for s in [' e ',' & ',' feat',' ft.',' x ',' part',',',';']): continue
        cnt[art]+=1
    report[g] = {'lines':len(out),'thin':{a:c for a,c in cnt.items() if c<10}}
    print(f'{g}: {len(lines)}->{len(out)} linhas, {len(report[g]["thin"])} magros')

json.dump(report, open('_thin.json','w'), ensure_ascii=False)
