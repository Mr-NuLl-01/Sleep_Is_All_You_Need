# Sleep Is All You Need / 睡一觉就够了
Bilingual revised edition, 26 December 2026. First circulation date retained: 22 December 2026. This is a conceptual technical satire with an exact toy model, not a peer-reviewed or empirical study.

- Sleep_Is_All_You_Need_Revised_EN.pdf, Sleep_Is_All_You_Need_Revised_CN.pdf — five-page editions.
- source/ — editable XeLaTeX files, common style and vector figure; build with `sh source/build.sh` (XeLaTeX, Latin Modern, Noto CJK fonts or Fandol).
- reproduction/verify_sleep.py — pure Python 3.9+ exact rational enumeration of the stochastic release rule in Section 3.1, Bellman/action checks, Table 2 and all_paths.csv. Run `python reproduction/verify_sleep.py` from this folder.
- reproduction/all_paths.csv — all 16 histories, six policies each, including exact fractional values.
- reproduction/plot_sensitivity.py — optional supplementary figure, requires matplotlib; `python reproduction/plot_sensitivity.py`. The accompanying sensitivity.pdf and sensitivity.png compare the six policies as the weekly release probability changes; they supplement Section 3.1 and Table 2 rather than constituting a numbered figure in the paper.
- source/reproduce.py — reproduces the deterministic calendar (Figure 1), the lamp/exposure example, and their exact checks; writes alarm.csv, lamp.csv and coordinates.tex in source/. Run `python source/reproduce.py`. It is independent of the stochastic verifier.
- index_card_3x5.pdf — two-page vector PDF in landscape 5×3 inch format, print 100% / actual size, both sides.
- REVISION_ZH.md — revision notes and literature comparison.

GitHub release v1.0 archives the corrected 26 December 2026 manuscript (revision 2.1). This revision corrects the probability domain and the threshold condition in Section 3.1, and the English title line. The examples and datasets are synthetic; the manuscript credits Chat GPT and Gemini as its AI authors.
