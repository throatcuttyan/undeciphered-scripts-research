#!/usr/bin/env python3
"""Frontier 5 first run: pattern statistics for Indus (M77), Linear A, Rongorongo.

Method (identical for all corpora):
  - sign inventory + token count + hapax count
  - unigram entropy H1 (plug-in and Miller-Madow corrected)
  - bigram conditional entropy H(X2|X1) (plug-in and Miller-Madow corrected),
    computed WITHIN sequences only (no cross-sequence bigrams)
  - Rao et al. (2009)-style normalised conditional entropy:
        D = (H1 - Hcond) / H1   (0 = random order, 1 = fully rigid order)
    plus the same D for a unigram-matched shuffle of the corpus (control)
  - positional statistics: share of tokens in first / last position for top signs
  - HELD-OUT PREDICTION TEST (the brief's checker, in miniature):
    split sequences 80/20 by sequence (seed 1977); train add-0.1 smoothed bigram
    model on train; report mean per-token log-probability (nats) and top-1
    next-sign accuracy on held-out sequences, vs a unigram-only baseline.
    A pattern claim only counts if the bigram model beats the unigram baseline
    out of sample.
"""
import json, math, random, re, sys
from collections import Counter, defaultdict
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
DATA = BASE / "data"
OUT = BASE / "results"
OUT.mkdir(exist_ok=True)

def entropy(counter, total, mm_bins=0):
    h = -sum((c / total) * math.log2(c / total) for c in counter.values())
    if mm_bins:  # Miller-Madow correction, in bits
        h += (mm_bins - 1) / (2 * total * math.log(2))
    return h

def analyse(name, seqs):
    seqs = [s for s in seqs if len(s) >= 1]
    tokens = [t for s in seqs for t in s]
    uni = Counter(tokens)
    N = len(tokens); V = len(uni)
    hapax = sum(1 for c in uni.values() if c == 1)
    H1 = entropy(uni, N)
    H1_mm = entropy(uni, N, mm_bins=V)
    # bigrams within sequences
    bi = Counter(); ctx = Counter()
    for s in seqs:
        for a, b in zip(s, s[1:]):
            bi[(a, b)] += 1; ctx[a] += 1
    nb = sum(bi.values())
    # conditional entropy H(B|A) = H(AB) - H(A over bigram contexts)
    hab = entropy(bi, nb)
    ha = entropy(ctx, nb)
    Hc = hab - ha
    # Miller-Madow: correct joint and marginal separately
    hab_mm = entropy(bi, nb, mm_bins=len(bi))
    ha_mm = entropy(ctx, nb, mm_bins=len(ctx))
    Hc_mm = hab_mm - ha_mm
    D = (H1 - Hc) / H1 if H1 else float("nan")
    # shuffle control: permute tokens within each sequence (keeps lengths + unigram counts)
    rng = random.Random(1977)
    shuf = []
    for s in seqs:
        s2 = list(s); rng.shuffle(s2); shuf.append(s2)
    bi2 = Counter(); ctx2 = Counter()
    for s in shuf:
        for a, b in zip(s, s[1:]):
            bi2[(a, b)] += 1; ctx2[a] += 1
    Hc_shuf = entropy(bi2, nb) - entropy(ctx2, nb)
    D_shuf = (H1 - Hc_shuf) / H1 if H1 else float("nan")
    # positional stats for top-5 signs
    first = Counter(s[0] for s in seqs if s)
    last = Counter(s[-1] for s in seqs if s)
    top = uni.most_common(10)
    pos = []
    for sign, c in top[:5]:
        pos.append({"sign": str(sign), "count": c,
                    "pct_first": round(100 * first[sign] / c, 1),
                    "pct_last": round(100 * last[sign] / c, 1)})
    # held-out prediction test
    idx = list(range(len(seqs))); rng2 = random.Random(1977); rng2.shuffle(idx)
    cut = int(0.8 * len(idx))
    train = [seqs[i] for i in idx[:cut]]; test = [seqs[i] for i in idx[cut:]]
    tr_uni = Counter(t for s in train for t in s)
    tr_bi = defaultdict(Counter)
    for s in train:
        for a, b in zip(s, s[1:]): tr_bi[a][b] += 1
    tr_ctx = {a: sum(c.values()) for a, c in tr_bi.items()}
    Vt = len(tr_uni); Nt = sum(tr_uni.values()); alpha = 0.1
    def uni_p(b): return (tr_uni[b] + alpha) / (Nt + alpha * Vt)
    def bi_p(a, b):
        if a in tr_bi: return (tr_bi[a][b] + alpha) / (tr_ctx[a] + alpha * Vt)
        return uni_p(b)
    ll_u = ll_b = 0.0; hits = 0; npred = 0
    for s in test:
        for a, b in zip(s, s[1:]):
            ll_u += math.log(uni_p(b)); ll_b += math.log(bi_p(a, b)); npred += 1
            if a in tr_bi and tr_bi[a].most_common(1)[0][0] == b: hits += 1
    res = {
        "corpus": name, "sequences": len(seqs), "tokens": N, "sign_types": V,
        "hapax_types": hapax, "mean_seq_len": round(N / len(seqs), 2),
        "H1_bits_plugin": round(H1, 4), "H1_bits_MM": round(H1_mm, 4),
        "Hcond_bits_plugin": round(Hc, 4), "Hcond_bits_MM": round(Hc_mm, 4),
        "D_normalised_plugin": round(D, 4), "D_shuffle_control": round(D_shuf, 4),
        "top10": [[str(s), c] for s, c in top],
        "positional_top5": pos,
        "heldout": {"n_predictions": npred,
                    "unigram_mean_logprob_nats": round(ll_u / npred, 4),
                    "bigram_mean_logprob_nats": round(ll_b / npred, 4),
                    "bigram_top1_accuracy": round(hits / npred, 4)},
    }
    return res

# ---------- Linear A (lineara.xyz, Unicode parsedInscription) ----------
def load_linear_a():
    txt = (DATA / "LinearAInscriptions.js").read_text(encoding="utf-8")
    seqs = []
    for m in re.finditer(r'"parsedInscription":\s*"((?:[^"\\]|\\.)*)"', txt):
        raw = m.group(1).encode().decode("unicode_escape").encode("latin1").decode("utf-8") \
            if "\\u" in m.group(1) else json.loads('"' + m.group(1) + '"')
        for line in raw.split("\n"):
            toks = [ch for ch in line if ch.strip() and not ch.isdigit()
                    and not (0x10100 <= ord(ch) <= 0x1013F)]  # drop Aegean numbers block chars handled below
            # keep only Linear A block U+10600..U+1077F plus word divider U+10100 excluded above
            # signs only: U+10600..U+10736 (A664). U+10740+ are numerals/fractions;
            # a single numeral char otherwise dominates ~25% of all tokens.
            toks = [ch for ch in toks if 0x10600 <= ord(ch) <= 0x10736]
            if toks: seqs.append(toks)
    return seqs

# ---------- Rongorongo (rongopy raw CSVs, Barthel codes) ----------
def load_rongorongo(mode="base"):
    seqs = []
    tj = DATA / "rongopy" / "ga_lstm" / "tablets" / "tablets.json"
    lines = []
    if tj.exists():
        d = json.loads(tj.read_text(encoding="utf-8"))
        for tab in d.values():
            for body in tab.values(): lines.append(body)
    for body in lines:
        if True:
            body = body.strip().strip("*")
            toks = []
            for chunk in re.split(r"[.\-:]", body):
                chunk = chunk.strip().rstrip("!*")
                if not chunk or chunk.startswith("?"): continue  # '?' = illegible, not a token
                m = re.match(r"^(\d{1,3})", chunk)
                if not m: continue
                code = m.group(1).zfill(3)
                if mode == "base": toks.append(code)
                else: toks.append(chunk)
            if toks: seqs.append(toks)
    return seqs

# ---------- Indus M77 (built by caller into data/m77_lines.json) ----------
def load_indus():
    p = DATA / "m77_lines.json"
    if not p.exists(): return None
    return [row["signs"] for row in json.loads(p.read_text())]

def load_rongorongo_horley():
    """Variant-level chunks mapped through rongopy's Horley (2021) encoding
    (~130 basic glyphs; ligatures decomposed). Unmapped chunks kept raw."""
    import importlib.util
    spec = importlib.util.spec_from_file_location(
        "horley", DATA / "rongopy" / "horley_encoding.py")
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    enc = mod.horley_encoding
    tj = DATA / "rongopy" / "ga_lstm" / "tablets" / "tablets.json"
    d = json.loads(tj.read_text(encoding="utf-8"))
    seqs = []
    for tab in d.values():
        for body in tab.values():
            toks = []
            for chunk in re.split(r"[.\-:]", body.strip().strip("*")):
                chunk = chunk.strip().rstrip("!*")
                if not chunk or chunk.startswith("?"): continue
                if not re.match(r"^\d", chunk): continue
                toks.extend(enc.get(chunk, chunk).split())
            if toks: seqs.append(toks)
    return seqs

results = {}
la = load_linear_a()
results["linear_a"] = analyse("Linear A (lineara.xyz GORILA transcription, Unicode signs, per line)", la)
rr = load_rongorongo("base")
results["rongorongo"] = analyse("Rongorongo (rongopy Barthel codes, base 3-digit code, per line, 13 tablets A-S subset)", rr)
# NOTE: a Horley-reduced Rongorongo run was attempted and dropped: rongopy's
# horley_encoding keys do not align with the tablets.json chunk encoding
# (mixed padded/unpadded namespaces produced 1,484 spurious types).
# Only granularities we can defend are reported.
ind = load_indus()
if ind: results["indus_m77"] = analyse("Indus M77 (Mahadevan 1977 digitisation, per line)", ind)
(OUT / "stats.json").write_text(json.dumps(results, indent=1, ensure_ascii=False))
print(json.dumps(results, indent=1, ensure_ascii=False))
