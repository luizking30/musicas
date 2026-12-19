import re, os, glob, sys, unicodedata

BASE = r"C:\Users\pc\Desktop\musicas"
OVF = r"C:\Users\pc\AppData\Local\Temp\devin.exe-overflows"

GENRE_SUFFIXES = ["Sertanejo","Funk","Forró/Pisadinha","Forro/Pisadinha","Samba/Pagode","Gospel",
    "Internacional","Eletrônico","Eletronico","Pop Nacional","Pop","Rap","Rock","Axé","MPB",
    "Pagode","Samba","Forró","Reggae","Flashback","Romântica","Brega","Country","Católica"]

FORRO_ARTISTS = ["wesley safadao","falamansa","avioes","calcinha","frank aguiar","trio nordestino",
    "magnificos","solange almeida","saia rodada","cavalo de pau","limao com mel","mastruz",
    "elba ramalho","dominguinhos","cavaleiros","mestrinho","genival","flavio jose"]

NEJO_ARTISTS = ["hugo e guilherme","joao bosco","gusttavo lima","israel e rodolffo","clayton e romario",
    "bruno e denner","leo e raphael","malu","rick rastro","countrybeat","felix","us agroboy",
    "gleydson","jiraya","ze felipe","eric land","ana castela","nattan","mari fernandez",
    "simone mendes","henrique e juliano","luan santana","wesley safadao","grelo","jorge e mateus",
    "luan pereira","lauana prado","fernando e sorocaba","marilia","diego","guilherme e benuto"]

def norm(s):
    s = unicodedata.normalize("NFKD", s)
    s = "".join(c for c in s if not unicodedata.combining(c))
    s = s.replace("’","'")
    return re.sub(r"\s+", " ", s).strip()

def parse_file(path):
    entries = []
    cur = None
    for raw in open(path, encoding="utf-8", errors="replace"):
        line = raw.rstrip("\n")
        if re.match(r"^\s*\d+\.\s", line):
            if cur: entries.append(cur.strip())
            cur = line.strip()
        elif cur and line.startswith(("    ", "     ")) and line.strip():
            cur += " " + line.strip()
        else:
            if cur:
                entries.append(cur.strip())
                cur = None
    if cur: entries.append(cur.strip())
    out = []
    for e in entries:
        m = re.match(r"^(\d+)\.\s+(.*)$", e)
        if not m: continue
        body = m.group(2)
        mt = re.match(r"^\[([^\]]+)\](?:\[[^\]]*\])?\s*(.*)$", body)
        if not mt: continue
        title = mt.group(1).strip()
        # limpa titulos tipo "Musica - melhores de X" -> "Musica"
        title = re.split(r"\s+-\s+(?:melhores|melhor|flash|clipe|video|as )", title, flags=re.I)[0].strip()
        rest = mt.group(2).strip()
        if rest.startswith(title):
            rest = rest[len(title):].strip()
        artists = [a for a in re.findall(r"\[([^\]]+)\]\[\d+\]", rest)]
        rest_clean = re.sub(r"\[[^\]]+\]\[\d+\]", " ", rest)
        rest_clean = re.sub(r"\s*\+\s*", " ", rest_clean)
        rest_clean = re.sub(r"\s+", " ", rest_clean).strip()
        # remove ano colado no fim (1984, 1997...)
        rest_clean = re.sub(r"\s*\(?\d{4}\)?\s*$", "", rest_clean).strip()
        for g in GENRE_SUFFIXES:
            if rest_clean.endswith(g):
                rest_clean = rest_clean[:-len(g)].strip()
        artists = [re.sub(r"\s*\(?\d{4}\)?\s*$", "", a).strip() for a in artists]
        if artists:
            art = " e ".join(a for a in artists if a and not a.isdigit())
        else:
            art = rest_clean
            # se artista comeca com o titulo (formato "Musica Artista"), tira o titulo
            if art.lower().startswith(title.lower()) and len(art) > len(title):
                art = art[len(title):].strip()
        # remove lixo tipo "3 m�sicas" das tabelas de artistas
        title = re.sub(r"\s*-\s*(melhores?|mais).*$", "", title, flags=re.I).strip()
        if re.search(r"\d+\s*m.sicas|�\s*melhor", title + art): continue
        if not title or not art: continue
        out.append((norm(title), norm(art)))
    return out

def existing(listfile):
    s = set()
    p = os.path.join(BASE, "listas", listfile)
    if os.path.exists(p):
        for ln in open(p, encoding="utf-8", errors="replace"):
            ln = ln.strip()
            if ln: s.add(norm(ln).lower())
    return s

def append(listfile, entries):
    ex = existing(listfile)
    p = os.path.join(BASE, "listas", listfile)
    seen = set()
    n = 0
    with open(p, "a", encoding="utf-8") as f:
        for t, a in entries:
            line = f"{t} - {a}"
            k = norm(line).lower()
            if k in ex or k in seen or not t or not a: continue
            seen.add(k)
            f.write(line + "\n")
            n += 1
    return n

ROUTES = {
    "4d83ef97": [("sertanejo-universitario.txt", None)],
    "42a887d1": "FORRO",
    "4a46299c": "FUNK",
    "998f7851": [("pagode.txt", None)],
    "9df22c4b": [("gospel.txt", None)],
    "56120da4": [("internacional.txt", None)],
    "1e561191": [("funk-antigo.txt", None)],
    "68a8eb7b": [("sertanejo-modao.txt", None)],
    "8f4f45c9": [("flashback.txt", None)],
    "af63c88e": [("axe.txt", None)],
    "9f1801b8": [("rock-br.txt", None)],
    "ccaf9d63": [("eletronica.txt", None)],
    "cde92426": [("rap.txt", None)],
    "152a5b46": [("pagode-antigo.txt", None)],
}

if __name__ == "__main__":
    for d, route in ROUTES.items():
        path = os.path.join(OVF, d, "content.txt")
        if not os.path.exists(path):
            print(d, "MISSING"); continue
        ents = parse_file(path)
        if route == "FORRO":
            f1, f2 = [], []
            for t, a in ents:
                al = a.lower()
                (f1 if any(k in al for k in FORRO_ARTISTS) else f2).append((t, a))
            print(d, "forro:", append("forro.txt", f1), "| piseiro:", append("piseiro.txt", f2))
        elif route == "FUNK":
            f1, f2 = [], []
            for t, a in ents:
                al = a.lower()
                (f1 if any(k in al for k in NEJO_ARTISTS) else f2).append((t, a))
            print(d, "funknejo:", append("funknejo.txt", f1), "| funk:", append("funk.txt", f2))
        else:
            for listfile, _ in route:
                print(d, listfile, "+", append(listfile, ents))
