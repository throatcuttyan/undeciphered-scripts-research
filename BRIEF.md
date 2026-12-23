# Frontier 5 — Undeciphered Scripts

*Scoping brief — written Dec 22, 2026, with the first run executed the same night on Shane's order ("Run them").*
*Scope rule (Shane, Dec 22): start at the top — the full public corpora, not pilot subsets. Where full scale hits a real wall, the wall is named, not the scope shrunk.*

## The precise question

Three writing systems survive in real, catalogued corpora and have resisted every decipherment attempt for a century or more: the **Indus Valley script** (~2600–1900 BCE), **Linear A** (Crete, ~1800–1450 BCE), and **Rongorongo** (Rapa Nui / Easter Island). Can computational pattern analysis at modern scale — sign-frequency statistics, positional and conditional entropy, sequence modelling, cross-corpus comparison, all run over the *complete* public corpora with held-out prediction as the test — extract structure that a century of human decipherers could not, and can any of it survive a strict falsification check?

The honest framing: nobody gets to claim a decipherment from statistics. What computation can legitimately do is (a) settle which structural claims about these corpora are actually true, (b) kill false ones cheaply, and (c) produce ranked, testable hypotheses where the field currently has folklore.

## Proven precedent — VERIFIED, INCLUDING THE FIGHT

- **Rao, Yadav, Vahia, Joglekar, Adhikari & Mahadevan, "Entropic Evidence for Linguistic Structure in the Indus Script," *Science* 324:1165, 2009.** Conditional entropy of Indus sign sequences (from Mahadevan's concordance) falls in the range of known linguistic systems and away from their nonlinguistic controls. Companion work: a first-order Markov model of the Indus script (*PNAS* 106:13685–13690, 2009, on the filtered EBUDS subset: 1,548 lines, ~7,000 sign occurrences) and an n-gram analysis (Yadav et al., *PLoS ONE* 5(3):e9501, 2010) recovering known positional regularities (e.g., sign 342 the most frequent sign in the corpus).
- **THE CRITIQUE, stated at full strength:** Farmer, Sproat & Witzel argued since 2004 ("The Collapse of the Indus-Script Thesis," *EJVS* 11(2)) that the Indus signs are a nonlinguistic symbol system, and answered Rao et al. in 2009 ("A Refutation of the Claimed Refutation…") by attacking the paper's two artificial control datasets as invented, and arguing that conditional entropy cannot in principle distinguish linguistic from nonlinguistic systems. Rao et al. published a point-by-point rebuttal (Univ. of Washington page). **The dispute is unresolved.** Any honest brief carries both sides: the entropy result is real arithmetic; what it *means* is contested by serious scholars.
- **Rongorongo precedent:** Barthel's 1958 catalogue is still the reference numbering. Guy (1990) identified a lunar-calendar passage on the Mamari tablet (text C) — the only partial reading with broad scholarly acceptance. Pozdniakov & Pozdniakov (2007) showed by frequency analysis that the working sign inventory is far smaller than Barthel's ~600 catalogue entries once ligatures and variants are folded (published reductions land anywhere from ~52 to ~125 basic signs depending on treatment). Fischer's 1997 claimed decipherment (a "procreation chant" key) is **not** accepted by the field. Ferrara et al. (*Scientific Reports*, 2024) radiocarbon-dated one tablet's wood to the 15th century — evidence the script may predate European contact.
- **Linear A precedent:** the standard corpus is GORILA (Godart & Olivier, *Recueil des inscriptions en linéaire A*, 5 vols, 1976–1985). Most syllabic signs are conventionally assigned the phonetic values of their Linear B look-alikes (the "AB" signs), which makes Linear A texts *pronounceable but not understandable* — the underlying language ("Minoan") remains unidentified, so transliteration is not decipherment. SigLA (Salgarella & Castellan, 2020) is building the open-access palaeographical database the field lacked.
- **The cautionary measurement (2026):** a catalogue-audit preprint (Zenodo DOI 10.5281/zenodo.22057706) showed that on Rongorongo, the *choice of sign catalogue alone* moves Rao-style normalised conditional entropy by 0.318 of its [0,1] scale, while the corpus's distance from its own shuffled control — the actual signal — is 0.077. **The catalogue moves the instrument about four times further than the signal.** This is the single most important fact for anyone running statistics on undeciphered scripts, and it shapes the checker below.

**Verdict: precedent verified, controversy included.** Computational analysis of these corpora is a real, published research lane with real results — and a real graveyard of overclaimed ones.

## Data sources — public/free, with access stated precisely

| Corpus | What exists | Access (verified Dec 22, 2026) |
|---|---|---|
| **Indus — Mahadevan 1977 (M77)** | 2,906 texts, 3,573 lines, 13,372 legible sign occurrences, 417-sign list (112 signs occur once) | The 1977 volume is print; the digitised concordance circulates openly on GitHub (e.g., the open-indus project rebuilds it from the indusscript.in export and verifies the published totals exactly: 13,372 tokens, sign 342 = 1,395 tokens). Machine-readable, free. |
| **Indus — ICIT (Wells & Fuls)** | The living corpus: 4,674 artifacts, 5,659 texts, 19,869 sign occurrences, 713-sign list (v2.9, May 2023) | **NOT freely downloadable.** The database (epigraphica.de) is access-by-request to the administrator. A copy circulates via the yajnadevam/lipi GitHub repo with **no licence stated** — usable for local analysis, not clean to redistribute. This is the named wall for the Indus lane: the best corpus is gated by an email, not a paywall. |
| **Linear A — GORILA via lineara.xyz** | Digital transcription of the full GORILA corpus in Unicode Linear A characters: 1,722 inscription entries (counted in the downloaded file, Dec 22, 2026) | Free download (single JS data file, ~1.6 MB). Transcription data; facsimile images carry their own rights (© École Française d'Athènes etc.) and are not needed for sequence analysis. |
| **Linear A — SigLA** | Palaeographical database of all Linear A inscriptions, sign-level images and occurrences | Open access web database (sigla.phis.me), CC BY-NC-SA 4.0 per its project paper. Web-browsable; no bulk dump advertised. |
| **Rongorongo — rongopy (de Souza)** | Barthel-code transcriptions of 13 classic tablets (A–S subset), plus Horley encoding map and Rapa Nui comparison texts | Free on GitHub, GPL-3.0. Santiago Staff transcription separately on GitHub/Zenodo, CC BY 4.0 (DOI 10.5281/zenodo.14251061). |
| **Rongorongo — CEIPP / kohaumotu.org** | Barthel-code transliteration of 25 documents / 314 passages | Free web resource; the basis of most published statistics. No bulk licence stated. |

Corpus sizes, stated plainly because they bound everything: Indus ~13–20k sign tokens depending on corpus; Linear A ~7–9k sign tokens; Rongorongo ~12–15k glyph tokens across only 26 surviving objects. **These are tiny corpora.** Every method below is chosen for small-data honesty (bias-corrected entropy, held-out tests), not big-data theatre.

## Full-scale scope (the top, not a pilot)

- **All three corpora, complete**, at every defensible sign-catalogue granularity (Mahadevan 417 vs Wells 713 for Indus; Barthel full vs Pozdniakov/Horley reductions for Rongorongo; GORILA sign list for Linear A) — because the catalogue audit proves granularity is a variable that must be reported, not a choice that can be hidden.
- A uniform measurement battery on all three: sign inventory and hapax structure, unigram entropy, bigram conditional entropy (bias-corrected), positional statistics, and — the decisive one — **held-out next-sign prediction** against a unigram baseline.
- Cross-corpus comparison against *known* systems run through the identical battery (Linear B, Old Tamil, English characters/words, plus nonlinguistic controls like heraldic/Vinča-style symbol sets where data exists), so every number has a calibrated neighbourhood instead of a vibe.
- Decipherment *claims* (there are new ones every year, now including AI-generated ones) get run through the checker below and graded, not amplified.

## First concrete executable step (with assets we already have)

1. Assemble the three corpora from the free sources above; record per-corpus provenance, licence, size, format. Where a corpus is gated (ICIT), say so and work with the open digitisation (M77) instead of routing around the gate.
2. Run the uniform battery on each corpus. For Indus, first reproduce the published anchors on M77 (13,372 tokens; sign 342 most frequent) — *reproduction of the known totals is the calibration check that our pipeline reads the corpus correctly before we trust any new number from it.*
3. Report every statistic **with its catalogue granularity and a shuffled-corpus control**, and run the held-out prediction test. Publish the run report with code, whatever the numbers say.

*(Executed Dec 22, 2026 — see `runs/undeciphered-scripts/REPORT.md`.)*

## The checker — real finding vs noise (STRICT)

**Pattern statistics are NOT decipherment.** Entropy in the "linguistic range" is not a reading; a frequent sign is not a known word; a plausible-sounding gloss is not evidence. The history of this field — Fischer's rongorongo key, dozens of Indus "decipherments," the Rao/Farmer war itself — is what happens when this rule is relaxed.

A claim from this program counts as a **real finding** only if it passes ALL of:

1. **Held-out prediction.** The claim is expressed as a model (of sign sequences, sign values, or structure) that predicts sign sequences in inscriptions it was not fitted on, on a pre-registered split, beating a unigram-frequency baseline out of sample. In-sample fit counts for nothing.
2. **Catalogue robustness.** The result survives re-running under the rival sign catalogues (M77 vs ICIT granularity; Barthel vs reduced rongorongo inventories). A result that flips when the catalogue changes is a property of the catalogue, not of the script — per the 2026 audit, this failure mode is larger than the signals being hunted.
3. **Control separation.** The statistic separates the target corpus from *both* directions of control — shuffled versions of itself and real nonlinguistic symbol systems — not just from artificial random/rigid extremes (the exact weakness Farmer/Sproat/Witzel identified in Rao et al. 2009).
4. **For any claimed reading (sound or meaning for a sign): an external anchor.** A bilingual, a name tied to a depicted object, a value fixed independently of the texts being read — plus correct prediction on held-out texts. No anchor, no reading, however beautiful the statistics. (This is the standard the open-indus project states for itself, and it is the right one.)

Anything failing a test is logged as noise or as a measurement result ("the corpus has property X under catalogue Y"), never promoted to a decipherment claim. Null results — e.g., a bigram model that cannot beat unigram out of sample — are findings about corpus size and method limits, and are reported as such.

## Honest risks & the real bottleneck

- **THE BOTTLENECK IS GROUND TRUTH, AND THERE ISN'T ANY.** No bilingual text exists for any of the three scripts (no Rosetta Stone); the Indus language family itself is disputed (Dravidian? language isolate? — and per Farmer et al., possibly not language at all); "Minoan" is a placeholder name for an unknown language; rongorongo's informant tradition was destroyed in the 1860s (the last knowledgeable readers died in the Peruvian slave-raid aftermath and epidemics). Computation can rank hypotheses; it cannot manufacture the external anchor a decipherment needs. **A finding from this program is a measurement or a falsified claim — a decipherment would require new archaeological evidence we cannot compute into existence.**
- **Tiny corpora, huge hypothesis space.** ~13k Indus tokens over 417 signs means most sign pairs never occur; every statistic is small-sample fragile. The $1M Iravatham Mahadevan Prize (announced January 2025 by the Tamil Nadu government) will attract a flood of AI-generated "decipherments"; the checker's job is to be the filter, not another claimant.
- **Catalogue disagreement is foundational.** Indus sign counts run 234 (Hunter) to 676+ (Wells) depending on how variants are split; rongorongo's run ~52 to ~600. There is no neutral choice, only reported ones.
- **Access wall, named precisely:** ICIT — the best Indus corpus — is request-gated by its administrator (not paid, not circumventable; an email request is the legitimate route, and drafting one is a decision for Shane). GORILA's print volumes and Barthel 1958 are library books; we work from their open digital transcriptions.

## Sources

- Rao et al. 2009, *Science* — summary and discussion: https://languagelog.ldc.upenn.edu/nll/?p=1374
- Farmer, Sproat & Witzel 2009, "A Refutation of the Claimed Refutation of the Nonlinguistic Nature of Indus Symbols": http://www.safarmer.com/Refutation3.pdf
- Rao et al., rebuttal: http://www.cs.washington.edu/homes/rao/IndusResponse.pdf
- Yadav et al. 2010, n-gram analysis of M77 (sign 342 most frequent; corpus totals): https://pmc.ncbi.nlm.nih.gov/articles/PMC2841631/
- Rao et al. 2009, Markov model / EBUDS (PNAS): http://www.pnas.org/cgi/data/0906237106/DCSupplemental/Supplemental_PDF
- Indus corpus reference (M77 and ICIT totals, sign-list history): https://www.edgepedia.org/indus-sign-corpus
- ICIT access terms (request to administrator): https://www.epigraphica.de/indus/menueindus.htm
- SigLA project paper (open-access database; GORILA print-only status): https://sigla.phis.me/paper.pdf
- Rongorongo corpus and Pozdniakov reduction (via 2026 preprint, unvetted — cited for corpus figures only): https://zenodo.org/records/19362491/files/Reading-Rongorongo-v2.pdf
- Pozdniakov & Pozdniakov 2007 and the state of rongorongo decipherment: https://en.wikipedia.org/wiki/Rongorongo_text_Ragitoki
- Open Indus project (M77 digitisation, held-out standard, corpus build): http://github.com/HarshInvader/open-indus
- Rongopy corpus and code (de Souza, GPL-3.0): https://jgregoriods.github.io/rongopy/
