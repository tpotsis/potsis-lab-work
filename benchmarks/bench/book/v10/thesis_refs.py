# -*- coding: utf-8 -*-
"""Reference list of the supervisor's PhD thesis (Potsis 2024, Concordia), parsed from the text layer
literature/txt/Potsis2024_PhD_thesis.txt (REFERENCES section, line 5705 to the end).
Supervisor 2026-12-28 00:50Z: "for the references find them from my phd thesis and just copy paste them there -
they are correct." -> match(book_ref) returns the thesis text of the same reference, or None.
Matching: first-author surname + year (letter suffix ignored), ties broken by shared title words."""
import re
import unicodedata

TXT = '/media/leonwang/WD5/Theodore/potsis-scratch/potsis-lab/benchmarks/literature/txt/Potsis2024_PhD_thesis.txt'
START = 5705


def _norm(s):
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower()
    return re.sub(r'[^a-z0-9 ]', ' ', s)


def parse():
    lines = open(TXT, encoding='utf-8').read().splitlines()[START:]
    entries, cur = [], []
    for l in lines:
        if not l.strip():
            continue
        if re.fullmatch(r'\s{20,}\d{1,3}\s*', l) or l.strip() == 'REFERENCES':
            continue                       # page numbers
        l = re.sub(r'\s{30,}\d{1,3}\s*$', '', l)   # page number at the end of a line
        if not l.startswith(' '):
            if cur:
                entries.append(' '.join(cur))
            cur = [l.strip()]
        else:
            cur.append(l.strip())
    if cur:
        entries.append(' '.join(cur))
    out = []
    for e in entries:
        if not re.match(r'^[A-Z][^\n]{0,200}?\b(1[89]\d\d|20\d\d)[a-z]?\b', e) or e.startswith(('case ', 'include')):
            continue
        e = re.sub(r'\s+', ' ', e)
        e = re.sub(r'(https?://\S+?)- (\S)', r'\1-\2', e)   # DOIs broken at a hyphen
        e = re.sub(r'(\w)- (\w)', lambda m: m.group(1) + '-' + m.group(2) if m.group(2).isupper() else m.group(1) + m.group(2), e)
        out.append(e)
    return out


def key(e):
    """(first surname, year) of a thesis entry: 'Surname, I., ... 2015a.' """
    m = re.search(r'\b(1[89]\d\d|20\d\d)[a-z]?\b', e)
    if not m:
        return None, None
    first = re.split(r'[,.(]', e)[0].strip()
    return _norm(first).strip(), m.group(1)


THESIS = parse()
INDEX = {}
for _e in THESIS:
    INDEX.setdefault(key(_e), []).append(_e)


def book_key(r):
    m = re.match(r'^\s*(.+?)\s*\((\d{4})[a-z]?\)', r)
    if not m:
        return None, None
    first = re.split(r'[,(]', m.group(1))[0].strip()
    return _norm(first).strip(), m.group(2)


def _surnames(authors):
    """Surnames of an author string 'Potsis, T., Ricci, A., & Stathopoulos, T.' -> ['potsis', 'ricci', 'stathopoulos']."""
    a = re.sub(r'\bet al\.?', '', authors).replace('&', ',').replace(' and ', ',')
    parts = [p.strip() for p in a.split(',')]
    return [_norm(p).strip() for p in parts if p and not re.fullmatch(r'([A-Z]\.\s?-?)+|[A-Z]', p.strip())]


def match(r):
    k = book_key(r)
    c = INDEX.get(k, [])
    if not c:
        return None
    m = re.match(r'^\s*(.+?)\s*\(\d{4}', r)
    bs = _surnames(m.group(1))
    placeholder = '[Full reference as in Potsis (2024)' in r or ' et al.' in m.group(1)
    good = []
    for e in c:
        ts = _surnames(re.split(r'\(?\b(?:1[89]\d\d|20\d\d)[a-z]?\b', e)[0])
        if placeholder or ts[:len(bs)] == bs[:len(ts)] and len(ts) == len(bs):
            good.append(e)
    if not good:
        return None
    w = set(t for t in _norm(r).split() if len(t) > 3)
    cand = max(good, key=lambda e: len(w & set(_norm(e).split())))
    if not placeholder and len(w & set(_norm(cand).split())) < 4:
        return None
    return cand


if __name__ == '__main__':
    print(len(THESIS), 'thesis entries')
    for e in THESIS[:5] + THESIS[-3:]:
        print('-', e[:160])
