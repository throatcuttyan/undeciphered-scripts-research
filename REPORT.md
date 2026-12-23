# Frontier 5 — Undeciphered Scripts: First Run Report

*Run: Dec 22, 2026, ~11:09 PM–12:20 AM EST, on Shane's order "Run them." Brief: `~/workspace/new_frontiers/05-undeciphered-scripts.md`. Code: `code/analyze.py` (kept, rerunnable). Full numbers: `results/stats.json`. All data free/public; nothing paid, nothing paywall-circumvented. Total run footprint on disk: ~9 MB.*

## Corpus availability — per script, with verdicts

### Indus Valley script — AVAILABLE (open digitisation), best corpus GATED
- **Mahadevan 1977 (M77): obtained and used.** Machine-readable export of the Roja Muthiah Research Library's indusscript.in database (Mahadevan 1977 / Input Data File 1980), pulled from the paragorth/Indus- GitHub repo (`data/im77/im77_corpus_lines.csv`, 559 KB, CSV). No licence stated on the export; the underlying concordance is a 1977 Archaeological Survey of India publication. Used locally for analysis.
- **ICIT (Wells & Fuls) — the living corpus (4,674 artifacts, 5,659 texts, 19,869 occurrences, 713 signs, v2.9 May 2023): NOT freely downloadable.** The database at epigraphica.de states access is granted by asking the administrator (email on the site). A copy circulates in the yajnadevam/lipi GitHub repo with **no licence stated**. Per the brief's rule, we did not build on the unlicensed copy; M77 is the working corpus. **Named wall: one email request to the ICIT administrator stands between us and the best Indus corpus. Not a paywall — a permission.**

### Linear A — AVAILABLE (full corpus, free download)
- **lineara.xyz digital GORILA: obtained and used.** Single JS data file (1.6 MB) with Unicode transcriptions of **1,722 inscription entries** (counted in the file). Transcription follows GORILA (Godart & Olivier 1976–85). Facsimile *images* in the same file carry third-party rights (e.g., © École Française d'Athènes) — not used; sequence analysis needs only the transcriptions.
- **SigLA** (Salgarella & Castellan): open-access web database, CC BY-NC-SA 4.0 per its project paper; browsable, no bulk dump advertised. Not needed for this run; it's the palaeography layer for later.
- GORILA itself remains print (publisher scans online). The digital transcription route is complete for our purposes.

### Rongorongo — AVAILABLE (partial corpus, free), full corpus scattered
- **rongopy (Jonas Gregorio de Souza): obtained and used.** GitHub, GPL-3.0 (LICENSE.md in repo). Barthel-code transcriptions of **13 classic tablets** (A, B, C, D, E, G, H, K, N, P, Q, R, S) in `ga_lstm/tablets/tablets.json` + per-tablet CSVs.
- **Not in rongopy:** the Santiago Staff (separately published, CC BY 4.0, Zenodo DOI 10.5281/zenodo.14251061 — downloadable, not pulled this run) and the small/fragmentary objects. The full 26-object corpus exists as the CEIPP transliteration via kohaumotu.org (25 documents / 314 passages; no bulk licence stated). **Verdict: ~13 of 26 objects in clean machine-readable form tonight; the rest is named, sourced, and fetchable — a completeness gap, not a wall.**

## Method (identical battery, all corpora)

Per corpus, sequences = inscription lines in reading order. Computed: sign inventory, token count, hapax count; unigram entropy H1 and bigram conditional entropy H(X₂|X₁), each plug-in **and** Miller–Madow bias-corrected; Rao-style normalised conditional entropy D = (H1 − Hcond)/H1 with a **within-sequence shuffle control** (same tokens, same lengths, order destroyed); positional shares for top signs; and the brief's checker in miniature — a **held-out prediction test**: 80/20 split by sequence (seed 1977), add-0.1-smoothed bigram model vs unigram baseline, scored on held-out lines only.

## Calibration — the pipeline reproduces the published anchors

On the raw M77 export (14,153 tokens), one token, "sign 0" (781 occurrences), is the export's placeholder for illegible signs. Removing it reproduces Mahadevan's published figures **exactly**: **13,372 legible tokens, 417 sign types, 112 hapax signs, sign 342 = 1,395 tokens** (independently verified by the open-indus project against the same totals). Top-frequency order — 342 > 99 > 59 ≈ 267 — matches Yadav et al. 2010 (342, then 99, 267, 59; ours swaps 59/267 by 5 tokens). The pipeline reads the corpus correctly; the numbers below can be trusted as arithmetic on M77.

## Results

| Corpus (granularity) | Lines | Tokens | Types | Hapax | H1 (bits) | Hcond plug-in / MM (bits) | D | D (shuffle) | Held-out bigram vs unigram (nats/token) | Bigram top-1 |
|---|---|---|---|---|---|---|---|---|---|---|
| **Indus** (M77, 417 signs) | 3,548 | 13,372 | 417 | 112 | 6.63 | 3.18 / 3.36 | **0.520** | 0.288 | **−3.32 vs −4.45 (bigram wins)** | 36.8% |
| **Linear A** (GORILA signs only, numerals excluded) | 3,119 | 6,213 | 294 | 107 | 6.32 | 4.16 / 4.47 | 0.342 | 0.302 | −4.31 vs −4.42 (bigram wins, barely) | 13.5% |
| **Rongorongo** (Barthel base codes, 13 tablets) | 229 | 11,739 | 568 | 159 | 7.21 | 4.72 / 5.06 | 0.346 | 0.277 | **−5.26 vs −5.09 (bigram LOSES)** | 8.5% |

### Indus — structure is real and predictively useful
- Conditional entropy (3.18 bits plug-in, 3.36 MM-corrected) sits far below unigram entropy (6.63) and the normalised D (0.52) is well clear of the shuffle control (0.29). **Direction and magnitude agree with Rao et al. 2009**: the corpus has strong sequential order of the kind their paper reported. (Rao et al. plotted entropy curves over token-set size rather than one headline number, so the comparison is qualitative — stated plainly.)
- The held-out test is the stronger statement: a bigram model predicts unseen Indus lines substantially better than sign frequencies alone (−3.32 vs −4.45 nats/token; 36.8% exact next-sign hits). The sequential structure **generalises to inscriptions the model never saw** — it passes test 1 of the brief's checker.
- Positional statistics reproduce the classic findings: **sign 342 is line-final in 70.7% of its 1,395 occurrences** (and line-initial in only 2.7%); **sign 267 is line-initial in 79.8%** of its occurrences. These are Mahadevan's own positional regularities, recovered from the raw export by generic code.
- **Honest caution (the Sproat point, visible in our own numbers):** the shuffle control's D is 0.29, not ~0 — much of the raw "structure" signal in short-sequence corpora is finite-sample bias, which is why the MM correction and the held-out test matter more than the entropy value itself. Our numbers support "the Indus corpus has real, generalising sequential structure." They do **not** — and per the brief's checker, cannot — establish that the script encodes language. That question stays exactly where the literature left it: open, with Farmer/Sproat/Witzel's nonlinguistic thesis unrefuted by statistics alone.

### Linear A — weak signal at line granularity; a corpus-shape caveat, not a verdict
- D = 0.34 vs shuffle 0.30 is a thin separation, and the held-out bigram edge is small (−4.31 vs −4.42). **Method caveat that explains most of it:** the unit here is the tablet *line* (mean 1.99 signs/line once numerals are excluded) — many lines are a single word or a word + quantity, so within-line bigrams barely exist to learn from. Word-level sequences (which GORILA's layout supports) are the right unit and are the named next step before any Linear A conclusion.
- Corpus-shape fact worth recording: in the full transcription including numerals, **a single Linear A numeral/fraction character (U+1076B) accounts for 2,257 of 8,967 line tokens (25.2%)** — the corpus is dominated by accounting quantities, which is why sign-only and sign+numeral statistics must never be mixed.

### Rongorongo — a clean null result at Barthel granularity
- Entropy statistics look superficially "structured" (D = 0.35 vs shuffle 0.28), **but the held-out test fails**: the bigram model is *worse* than the unigram baseline on unseen lines (−5.26 vs −5.09 nats/token). At 568 base-code types over 11,739 tokens, the model is too sparse to generalise — the apparent structure does not survive the checker's first test.
- This is our own confirmation, from the prediction side, of the published catalogue problem: Barthel's catalogue (with ligatures/variants folded only to base codes) is the wrong granularity for sequence modelling. The published reductions (Pozdniakov ~52–120 basic signs; Horley ~125) exist precisely because of this. A Horley-reduced rerun was attempted and **dropped**: rongopy's Horley mapping keys don't align with its tablets.json chunk encoding (mixed padded/unpadded namespaces produced 1,484 spurious types) — reported here rather than silently fixed, because a massaged mapping would be exactly the kind of quiet catalogue choice the 2026 audit preprint (Zenodo 10.5281/zenodo.22057706) warns moves the instrument more than the signal.

## What this run did NOT do
No decipherment is claimed, for any script, at any point. No sign was assigned a sound or a meaning. Every number above is a measurement of a named corpus under a named catalogue, with its control — which is what the brief's checker requires before anything stronger is even discussed.

## Named next steps / named walls
1. **Indus (next step, no wall):** rerun the battery at ICIT granularity *if* access is granted — the legitimate route is an access-request email to the ICIT administrator (epigraphica.de). Drafting/sending that email is Shane's call. Until then, M77 work continues: EBUDS-style filtered subset (single-line, unambiguous texts) for a like-for-like check against Rao et al.'s PNAS Markov results, plus sign-pair network analysis.
2. **Linear A (next step, no wall):** rebuild sequences at **word level** (split lines on the word-divider, keep numeral groups attached to their words as separate features) and rerun. The line-level numbers above should be treated as a lower bound, not a result.
3. **Rongorongo (next step, small wall of labour):** hand-verify a Pozdniakov/Horley reduction mapping against the Barthel transcription (the automated mapping failed alignment — see above), add the Santiago Staff (CC BY 4.0) and CEIPP texts for the remaining objects, then rerun the held-out test at reduced granularity. The prediction to beat: if the reduced catalogue is right, the bigram model should flip from losing to winning out of sample. That is a falsifiable test of the catalogue itself.
4. **Standing wall for the whole direction (from the brief):** no external anchor (bilingual, name-tag, independently fixed value) exists for any of the three scripts. Computation can keep falsifying claims and sharpening structure; a decipherment needs new archaeological evidence. The $1M Mahadevan Prize (announced Jan 2025) guarantees a flood of AI "decipherments" — this program's checker is built to grade them, not join them.

## Files
- Brief: `~/workspace/new_frontiers/05-undeciphered-scripts.md`
- Code: `code/analyze.py` — reruns the whole battery from the data in `data/`
- Data kept (9 MB total): `data/im77/` (M77 export + its README), `data/m77_lines.json` (cleaned M77 lines), `data/LinearAInscriptions.js` (lineara.xyz), `data/rongopy/` (GPL-3.0 corpus, trimmed to tablets + encodings)
- Numbers: `results/stats.json`
- Cleaned: the 209 MB open-indus clone and all tarballs/intermediates were deleted after use (its fetch script timed out twice on this connection; the M77 export was obtained directly from its upstream source instead — same file the open-indus build consumes, verified against Mahadevan's published totals).
