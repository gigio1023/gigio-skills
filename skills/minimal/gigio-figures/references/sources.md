# Sources and Maintenance

## Design and perception foundations

- Edward Segel and Jeffrey Heer (2010), *Narrative Visualization: Telling Stories with Data*, IEEE TVCG (author-driven vs. reader-driven, explanatory vs. exploratory).
- Jock D. Mackinlay (1986), *Automating the Design of Graphical Presentations of Relational Information*, ACM TOG (expressiveness and effectiveness).
- Jacques Bertin (1967/1983), *Semiology of Graphics*; Leland Wilkinson (2005), *The Grammar of Graphics*; Tamara Munzner (2014), *Visualization Analysis and Design*.
- Deokgun Park et al. (2018), *Atom: A Grammar for Unit Visualizations*, IEEE TVCG.
- Steven P. Dow et al. (2010), *Parallel Prototyping Leads to Better Design Results, More Divergence, and Increased Self-Efficacy*, ACM TOCHI; David G. Jansson and Steven M. Smith (1991), *Design Fixation*, Design Studies.
- William S. Cleveland and Robert McGill (1984), *Graphical Perception*, JASA; Claus O. Wilke (2019), *Fundamentals of Data Visualization* (proportional ink); Edward R. Tufte (1983), *The Visual Display of Quantitative Information* (Lie Factor, layering, small multiples).
- Anne Treisman (1985), *Preattentive Processing in Vision*; Richard E. Mayer (2009), *Multimedia Learning* and John Sweller (1988), Cognitive Load Theory (split-attention).
- Gerd Gigerenzer and Ulrich Hoffrage (1995), *How to Improve Bayesian Reasoning Without Instruction* (frequency framing); Steven L. Franconeri, Lace M. Padilla, Priti Shah, Jeffrey M. Zacks and Jessica Hullman (2021), *The Science of Visual Data Communication*, Psychological Science in the Public Interest; George E. Newman and Brian J. Scholl (2012), *Bar Graphs Depicting Averages Are Perceptually Misinterpreted*, Psychonomic Bulletin & Review (within-the-bar bias).
- Ben Shneiderman (1996), *The Eyes Have It: A Task by Data Type Taxonomy* (overview first, zoom and filter, details on demand).
- Arnold Wilkins et al. (1984), *A Neurological Basis for Visual Discomfort*, Brain; Gustavo M. Machado, Manuel M. Oliveira and Leandro A. F. Fernandes (2009), *A Physiologically-based Model for Simulation of Color Vision Deficiency*, IEEE TVCG; W3C WCAG 2.1 (SC 1.4.1, 1.4.3, 1.4.11).
- Extended studio/AI-lab visual reference gallery (40 verified references across Anthropic, OpenAI, Google/DeepMind, Stripe, Linear, Vercel, Notion, FT, Economist, NYT, Pudding, OWID, Datawrapper) and full 6-layer theory canon: [research canon](https://github.com/gigio1023/gigio-skills/blob/main/docs/research-canon/README.md).

## Maintenance rule

> A complaint about one figure adds a fixture first. Change a rule only when the accept and reject sets still hold, and write down when the older instruction still applies.

No check that rejects an accepted figure may stay at `error` level. When editing `assets/tokens.json` or any script under `scripts/`, run:

```bash
uv run --with matplotlib --with numpy python -m unittest discover -s tests -v
```
