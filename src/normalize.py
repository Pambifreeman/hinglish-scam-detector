import re, random, time
rng = random.Random(0)
LEET = {"a": ["4", "@"], "e": ["3"], "i": ["1", "!"], "o": ["0"], "s": ["5", "$"], "t": ["7"]}

def leet(text, p=0.5):
    return "".join(rng.choice(LEET[c.lower()]) if (c.lower() in LEET and rng.random() < p) else c for c in text)

def spaced(text):
    return "  ".join(" ".join(w) if rng.random() < 0.7 else w for w in text.split(" "))

def separated(text):
    sep = rng.choice([".", "_", "-"])
    return " ".join(sep.join(w) if (len(w) > 2 and rng.random() < 0.7) else w for w in text.split(" "))

def shout(text): return text.upper()
def combo(text): return spaced(leet(text, 0.4))

PERTURBATIONS = {"ALL CAPS (sanity check)": shout, "spaced letters": spaced,
                 "dots/underscores/dashes": separated, "leetspeak": leet, "leetspeak + spaced": combo}

LEET_BACK = {"0": "o", "1": "i", "3": "e", "4": "a", "5": "s", "7": "t"}
SYM_BACK = {"@": "a", "$": "s", "!": "i"}
KEEP = re.compile(r"^\d+(st|nd|rd|th|am|pm|gb|mb|kb|kg|km|gm|ml|hrs?|mins?|days?|x|g)$", re.I)
CODE = re.compile(r"^[A-Z]{2,}\d+$")

def fix_token(tok):
    letters = sum(c.isalpha() for c in tok)
    if (letters < 2 or letters / len(tok) < 0.6 or KEEP.match(tok) or CODE.match(tok)
            or "XX" in tok or "/" in tok or "http" in tok.lower()):
        return tok
    out = []
    for i, ch in enumerate(tok):
        prev_alpha = bool(out) and out[-1].isalpha()
        nxt = tok[i + 1] if i + 1 < len(tok) else ""
        if ch in LEET_BACK and (prev_alpha or nxt.isalpha()):
            out.append(LEET_BACK[ch])
        elif ch in SYM_BACK and prev_alpha and (nxt.isalpha() or nxt in SYM_BACK):
            out.append(SYM_BACK[ch])
        else:
            out.append(ch)
    return "".join(out)

def _join_runs(text, sep):
    pat = r"(?<![A-Za-z0-9])(?:[A-Za-z0-9@$!]" + re.escape(sep) + r"){2,}[A-Za-z0-9@$!](?![A-Za-z0-9])"
    return re.sub(pat, lambda m: m.group(0).replace(sep, ""), text)

def normalize(text):
    t = text
    for sep in ["_", ".", "-", " "]:
        t = _join_runs(t, sep)
    t = re.sub(r"_+(?![A-Za-z0-9_])", "", t)
    if re.search(r"\S\s{2,}\S", t):
        fixed = []
        for c in re.split(r"\s{2,}", t):
            toks = c.split(" ")
            fixed.append("".join(toks) if len(toks) >= 2 and all(len(x) == 1 for x in toks) else c)
        t = " ".join(fixed)
    t = " ".join(fix_token(tok) for tok in t.split(" "))
    return re.sub(r"\s{2,}", " ", t).strip()

for s in ["Your account will be blocked today, click here to update KYC now"]:
    for name, fn in PERTURBATIONS.items():
        p = fn(s); print(f"{name:26} {p!r}  ->  {normalize(p)!r}")
