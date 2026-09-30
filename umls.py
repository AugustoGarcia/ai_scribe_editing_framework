import re
from functools import cache
from config import UMLS_DIR, UMLS_IGNORE, UMLS_BAD_TOKENS, UMLS_COLLAPSE_GROUPS, UMLS_ALLOWED_SEMANTIC_TYPES
 
def norm(s):
    return re.sub(r"\s+", " ", re.sub(r"[^a-z0-9 ]+", " ", str(s).lower().replace(".", ""))).strip()
 
CANON = {norm(v): norm(k) for k, vs in UMLS_COLLAPSE_GROUPS.items() for v in vs}
 
@cache
def load():
    with open(UMLS_DIR / "MRSTY.RRF", encoding="utf-8", errors="ignore") as f:
        valid = {c[0] for c in (l.split("|") for l in f) if len(c) >= 4 and c[3] in UMLS_ALLOWED_SEMANTIC_TYPES}
    term2cui, names = {}, {}
    with open(UMLS_DIR / "MRCONSO.RRF", encoding="utf-8", errors="ignore") as f:
        for c in (l.split("|") for l in f):
            if len(c) >= 15 and c[1] == "ENG" and c[0] in valid and (t := norm(c[14])):
                term2cui.setdefault(t, set()).add(c[0])
                names[c[0]] = CANON.get(t, t)
    return term2cui, names
 
 
def candidates(text, term2cui):
    w = norm(text).split()
    return [(i, i + n, c) for n in range(6, 0, -1) for i in range(len(w) - n + 1)
            if not UMLS_BAD_TOKENS & set(w[i:i + n]) for c in term2cui.get(" ".join(w[i:i + n]), ())], len(w)
 
def resolve(cands, n_words, persisting, names):
    spans = {}
    for s, e, c in cands:
        spans.setdefault((s, e), set()).add(names[c])
    claimed, out = [False] * n_words, set()
    for (s, e), ns in sorted(spans.items(), key=lambda kv: (kv[0][0] - kv[0][1], kv[0][0])):
        ns = sorted(ns - {""})
        if not ns or any(claimed[s:e]):
            continue
        claimed[s:e] = [True] * (e - s)
        if not persisting & set(ns) and ns[0] not in UMLS_IGNORE:
            out.add(ns[0])
    return out
 
def change_count(draft, final):
    term2cui, names = load()
    (b, nb), (a, na) = candidates(draft, term2cui), candidates(final, term2cui)
    persisting = {names[c] for *_, c in b} & {names[c] for *_, c in a} - {""}
    return len(resolve(a, na, persisting, names)) + len(resolve(b, nb, persisting, names))
 