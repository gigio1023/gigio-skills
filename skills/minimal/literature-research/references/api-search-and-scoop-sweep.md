# Multi-API Search and Scoop-Check Sweep

Use when a quick web scan misses canonical venues, under-review preprints, exact BibTeX DOIs, or cross-community prior art under different terminology.

## 1. Multi-source retrieval and deduplication

Do not rely on a single search engine or keyword string. Combine complementary indexes according to field:

- **arXiv & OpenReview**: recent preprints, workshops, ICLR/NeurIPS/ICML submissions, and public peer reviews (critical for catching concurrent work submitted in the last 90 days).
- **DBLP & Crossref**: authoritative publication metadata, exact venue/year, and canonical DOIs (detects when an arXiv preprint has already been published at a conference or journal).
- **OpenAlex & Semantic Scholar**: backward and forward citation snowballing from 3–5 seed papers and normalized citation graphs.
- **GitHub / code registries (last 90 days)**: catches released harnesses, benchmarks, and exploits before a paper appears on arXiv.

Deduplicate retrieved records in order: **canonical DOI -> arXiv ID (ignoring version suffix, recording latest version) -> normalized title + first author**. Respect API rate limits, paginate explicitly when counting coverage, and record the search date and exact queries.

## 2. Scoop-check discipline (novelty verification)

Separate the **research problem**, **core mechanism**, **threat model**, and **evaluation setting** before querying:

1. **Cross-community synonym expansion**: Strip branded method names and translate the core operation into adjacent vocabularies (for example, ML "representation engineering" vs. security "activation steering" vs. systems "runtime tainting").
2. **Minimum 3-angle sweep**: (a) exact problem + mechanism terms, (b) label-stripped adjacent-field synonyms, (c) forward citations of the 3–5 closest foundational papers + OpenReview / recent GitHub sweep.
3. **Side-by-side Delta Table**: Compare the closest 3–5 matches explicitly on problem, mechanism, threat model/assumptions, measured evidence, and **defensible delta** (what remains genuinely new, or what exact overlap scoops the claim).
4. **Honest coverage limits**: Never report "no hits found" as proof of novelty; state exact databases queried, date window, query strings, and unsearched venues or languages.
