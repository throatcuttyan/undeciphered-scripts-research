# Undeciphered Scripts — a first pattern-analysis run, with its checker

**Frontier 5 · First run: December 22, 2026 · Preliminary results, labelled preliminary**

Three writing systems have resisted decipherment for a century or more: the **Indus Valley script** (~2600–1900 BCE), **Linear A** (Crete, ~1800–1450 BCE), and **Rongorongo** (Rapa Nui). This repository publishes a first uniform pattern-analysis run over the complete public corpora of all three — sign inventories, entropy statistics with bias correction and shuffle controls, positional statistics, and a held-out next-sign prediction test — together with the code and data needed to rerun every number.

**No decipherment is claimed, for any script, at any point.** No sign is assigned a sound or a meaning. Every result below is a measurement of a named corpus under a named sign catalogue, with its control.

## Headline results (full detail in REPORT.md)

| Corpus | Held-out bigram vs unigram (nats/token) | Verdict |
|---|---|---|
| **Indus** (Mahadevan 1977, 417 signs, 13,372 tokens) | **−3.32 vs −4.45 — bigram wins** | Real, generalising sequential structure; direction and magnitude agree with Rao et al. 2009. Does **not** establish that the script encodes language. |
| **Linear A** (GORILA transcription, 294 signs, 6,213 tokens) | −4.31 vs −4.42 — bigram wins, barely | **Preliminary.** Tablet lines average 1.99 signs; word-level sequences are the named next step before any conclusion. |
| **Rongorongo** (Barthel base codes, 13 tablets, 11,739 tokens) | **−5.26 vs −5.09 — bigram LOSES** | **Null result.** Apparent entropy structure failed the held-out prediction test at this catalogue granularity (568 types). Reported as a finding about corpus/catalogue limits. |

## Calibration

On the raw Mahadevan 1977 export, removing the export's placeholder token for illegible signs reproduces Mahadevan's published figures **exactly**: 13,372 legible tokens, 417 sign types, 112 hapax signs, sign 342 = 1,395 tokens. The pipeline reads the corpus correctly before any new number is trusted.

## The checker

A claim from this program counts as a real finding only if it passes **all** of: (1) held-out prediction against a unigram baseline on a pre-registered split; (2) catalogue robustness across rival sign inventories; (3) control separation from both shuffled versions of itself and real nonlinguistic symbol systems; (4) for any claimed reading, an external anchor (bilingual, name-tag, independently fixed value) plus correct prediction on held-out texts. Anything failing is logged as noise or as a measurement result — never promoted to a decipherment claim. Null results are findings and are reported as such. See `BRIEF.md` for the full brief and checker.

## Contents

- `REPORT.md` — the first run report (corpus availability and verdicts, method, calibration, results, named next steps and walls)
- `BRIEF.md` — the scoping brief, including precedent (Rao et al. 2009 *and* the Farmer/Sproat/Witzel critique), data sources, and the strict checker
- `code/analyze.py` — reruns the whole battery from the data in `data/`
- `results/stats.json` — the full numbers
- `data/` — the corpora as used (provenance and licences in REPORT.md): `im77/` (Mahadevan 1977 digitisation export), `m77_lines.json` (cleaned M77 lines), `LinearAInscriptions.js` (lineara.xyz GORILA transcription — transcriptions only; facsimile images carry third-party rights and are not included), `rongopy/` (GPL-3.0, licence included in that folder)

## Named walls and next steps

- **Indus:** the living ICIT corpus (Wells & Fuls) is access-by-request to its administrator — not used, not circumvented. M77 work continues meanwhile.
- **Linear A:** rebuild sequences at word level and rerun.
- **Rongorongo:** hand-verify a Pozdniakov/Horley sign reduction, add the Santiago Staff (CC BY 4.0), rerun the held-out test. Prediction: if the reduced catalogue is right, the bigram model flips from losing to winning out of sample.
- **Standing wall:** no external anchor exists for any of the three scripts. Computation can falsify claims and sharpen structure; a decipherment needs new archaeological evidence.

## License

MIT (see `LICENSE`) for the code, report, and original material in this repository. Included third-party corpora keep their own terms as noted above and in REPORT.md; the rongopy corpus is GPL-3.0 under its own licence file.
