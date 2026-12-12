<div align="center">

<img src="assets/logo.svg" alt="Mplus Methods Notes logo: the three nodes of a mediation model" width="80">

# Mplus Methods Notes · Mplus 方法筆記

**Teaching notes and fixed-seed synthetic Mplus examples for mediation, moderation, latent transition analysis, mover–stayer and multiple-group LTA; a learning resource, not a replication package.**

![Python 3.10+, standard library only](https://img.shields.io/badge/Python-3.10%2B_standard_library-356484)
![Mplus: your own licensed copy](https://img.shields.io/badge/Mplus-your_own_licensed_copy-555)

English · [繁體中文](README.zh-TW.md)

[Watch the demo](#demo) · [Features](#features) · [Architecture](#architecture) · [Run the examples](#run-the-examples) · [What this is not](#boundaries) · [Check](#check) · [Related projects](#related-projects) · [Changelog](#changelog) · [Citation](#citation) · [Star History](#star-history)

<img src="assets/hero.svg" alt="Diagram of the five examples: mediation, moderation, latent transitions, mover–stayer LTA and multiple-group LTA, each labelled with its model.inp path" width="900">

</div>

A small collection of teaching notes and synthetic Mplus examples for mediation, moderation, latent transition analysis, mover–stayer models, and multiple-group LTA. Maintained by Ruipeng LU.

This is a curated learning resource, not an empirical replication package. All example data are generated from fixed random seeds. No survey microdata, unpublished manuscripts, fitted research outputs, or original repository histories are included.

<a id="demo"></a>

<a href="https://www.youtube.com/watch?v=r0wtwrbc3PQ"><img src="https://i.ytimg.com/vi/r0wtwrbc3PQ/maxresdefault.jpg" alt="Five Mplus examples with synthetic data" width="560"></a>
<br><sub>Five Mplus examples with synthetic data (1:48) · English / 繁體中文 captions · synthetic data</sub>

| Topic | Guide | Synthetic example |
|---|---|---|
| Mediation | [Indirect effects](notes/mediation.md) | [Linear mediation](examples/mediation/model.inp) |
| Moderation | [Interactions](notes/moderation.md) | [Observed product term](examples/moderation/model.inp) |
| LTA | [States and transitions](notes/lta.md) | [Two waves, two classes](examples/lta/model.inp) |
| Mover–stayer LTA | [Stable and changing subpopulations](notes/mover-stayer.md) | [Three waves, two states](examples/mover-stayer/model.inp) |
| Multiple-group LTA | [Group comparisons](notes/multiple-group.md) | [Known groups with distinct transitions](examples/multiple-group/model.inp) |

[Follow five Mplus examples using synthetic data](https://www.youtube.com/watch?v=r0wtwrbc3PQ), from reading an indirect effect and an interaction coefficient to reading transition probabilities for two known groups.

## Features

<p align="center"><img src="assets/features-overview.png" width="100%" alt="Figure 1: six numbered terminal frames. 1 generate_synthetic.py writes 1,200 rows for each example and the Python check passes; 2 INDIRECT 0.257 in mediation.out; 3 XW 0.407 in moderation.out; 4 the LTA transition table, row 1 column 2 is 0.262; 5 the movers' transition 0.432; 6 the same transition in group 0 (0.232) and group 1 (0.455)"></p>
<p align="center">Figure 1. The five examples and the output line each one asks you to read (frames of the <a href="https://www.youtube.com/watch?v=r0wtwrbc3PQ">demo video</a>)</p>

The frames are only cropped, scaled and marked. Panel 1 shows the Python generator and check. Panels 2–6 show lines taken from the Mplus 9 output of one batch run on Windows on 2026-12-01, using data from `scripts/generate_synthetic.py`. The data are synthetic and each value comes from that single run; the outputs are not in this repository. The video used commit `ca2958e`; `examples/`, `notes/` and `scripts/` are unchanged on `main`, and the batch inputs differ from `examples/*/model.inp` only in the `DATA: FILE` name.

1. **Generate the data.** `scripts/generate_synthetic.py` writes 1,200 rows for each example from seed 20261110 plus one offset per topic. `scripts/validate_examples.py` generates the files twice, checks that they match and prints `PASS`.
2. **Mediation.** The input defines `indirect = a*b`. Read the `INDIRECT` row under New/Additional Parameters; this run estimated 0.257.
3. **Moderation.** The input defines the product term `xw = x*w`. Read the `XW` row under `Y ON`; this run estimated 0.407.
4. **Latent transition analysis.** In the transition table, rows are wave-1 classes and columns are wave-2 classes. Row 1, column 2 is the probability of moving from class 1 to class 2; this run estimated 0.262.
5. **Mover–stayer LTA.** The input fixes the stayers' transitions (`ms#2`) so they keep their class. For movers (`MS = 1`) in class 1 at the first wave, this run estimated 0.432 for moving to class 2.
6. **Multiple-group LTA.** `KNOWNCLASS` sets the two observed groups. The same transition was 0.232 in group 0 and 0.455 in group 1. A difference between groups still needs a formal test.

## Architecture

<p align="center"><a href="assets/architecture.svg"><img src="assets/architecture.png" width="100%" alt="Figure 2: inside the repository, 1 generate_synthetic.py writes 3 synthetic.dat; 2 validate_examples.py calls the generator and checks 4 the five model.inp files; 5 notes and 6 VALIDATION.md and PROVENANCE.md. Outside the repository, 7 your licensed Mplus reads model.inp and synthetic.dat and writes 8 model.out; the notes link to 9 the Mplus User's Guide"></a></p>
<p align="center">Figure 2. What runs inside and outside the repository (main 3cb32e3)</p>

Solid arrows run a program or write a file; dashed arrows read. The numbers match the boxes.

- **Inside the repository (1–6).** The generator uses random numbers only and writes each example's `synthetic.dat` and `examples/synthetic-manifest.json` (1, 3). Git ignores both. The offline check calls the generator twice in temporary folders, checks rows, columns, finite values and 0/1 coding, confirms that each `model.inp` reads `synthetic.dat`, and checks local Markdown links (2, 4). It reports `"mplus_estimation": "NOT_RUN"`. The notes explain which output line answers each question (5); `VALIDATION.md` and `PROVENANCE.md` record what has been checked and where the material came from (6).
- **Outside the repository (7–9).** Run `mplus model.inp` in an example folder with your own licensed copy; the LTA examples need mixture features (7). Mplus writes `model.out` next to the input, and Git ignores `*.out`, `*.gh5` and `*.log` (8). The notes link to the relevant chapters of the Mplus User's Guide (9).

## Run the examples

Python 3.10+ generates the data without external packages:

```bash
python3 scripts/generate_synthetic.py
python3 scripts/validate_examples.py
```

Then use your licensed Mplus installation from an example directory:

```bash
cd examples/mediation
mplus model.inp
```

The latent-variable examples require Mplus features appropriate for mixture models. The Python check verifies data dimensions, finite values, binary coding, deterministic generation, and local documentation links. **Mplus estimation has not been run for this initial publication**: syntax, convergence, class enumeration, and inferential adequacy still need validation in Mplus. See [validation status](VALIDATION.md).

For the demo video on 2026-12-01, the five examples were run once as a batch in Mplus 9 on Windows, with data from `scripts/generate_synthetic.py`. All five reported normal termination with no warnings. The three mixture models replicated the best log likelihood, and Mplus recommended rerunning with at least twice the random starts; that rerun was not done. These outputs are not part of the repository, and one run does not cover the checks that [validation status](VALIDATION.md) still lists as not evaluated.

<a id="boundaries"></a>

## What this is not

- Not an empirical replication package. The examples use invented variables and parameters; they do not reproduce or validate the findings of the archived research models.
- A passing Python check is not evidence that Mplus accepted or estimated a model.
- Synthetic examples do not establish causal identification. Statistical recovery, power and model selection have not been evaluated.
- No redistribution license is granted yet; see [provenance and licensing](PROVENANCE.md).
- Mplus is a separate commercial product, and this repository is not affiliated with its authors.

<a id="check"></a>

## Check

`scripts/validate_examples.py` prints a JSON summary. On 2026-12-09, after the figures were added, it reported:

```json
{
  "status": "PASS",
  "synthetic_examples": 5,
  "rows_each": 1200,
  "deterministic": true,
  "local_links_checked": 35,
  "mplus_estimation": "NOT_RUN"
}
```

`NOT_RUN` means the script does not start Mplus. The repository has no CI workflow, so run this check yourself after changing an example or a link.

## How this collection relates to the original repositories

The older `Mediation`, `Moderation`, `LTA-report`, `Mover-stayer-LTA`, and `Multiple-group-LTA` repositories are preserved privately. The first mostly held fitted output; `Moderation` held only a short README; the LTA repositories mixed model input, data, output, and writing. This collection reorganizes the topics and supplies new illustrative examples rather than exposing those original materials. See [provenance and licensing](PROVENANCE.md).

## References

Use the official [Mplus User's Guide](https://www.statmodel.com/ugexcerpts.shtml) for command semantics and supported model specifications. The guides below link to the relevant official chapters. Mplus is a separate commercial product; this repository is not affiliated with its authors.

## Changelog

| Date | Changes | Pull request |
| --- | --- | --- |
| 2026-12-09 | Added Features, Architecture and Related projects documentation to the README. | [#3](https://github.com/lzhs1995/mplus-methods-notes/pull/3) |
| 2026-12-06 | Added a front page and documented the 2026-12-01 demo batch. | [#2](https://github.com/lzhs1995/mplus-methods-notes/pull/2) |
| 2026-12-05 | Added the Mplus walkthrough to both READMEs. | [#1](https://github.com/lzhs1995/mplus-methods-notes/pull/1) |

No tagged releases yet. Full history: [CHANGELOG.md](CHANGELOG.md) and [merged pull requests](https://github.com/lzhs1995/mplus-methods-notes/pulls?q=is%3Apr+is%3Amerged).

## Related projects

This repository is not a GitHub fork and contains no third-party code. No other GitHub project supplies code, data or a design used here. The examples depend on Mplus, which is not on GitHub, and on its documentation.

<p align="center"><a href="assets/related-projects.svg"><img src="assets/related-projects.png" width="100%" alt="Figure 3: mplus-methods-notes needs Mplus to estimate the examples, uses the Mplus User's Guide as the reference for commands, and reorganizes the topics of five earlier private repositories by the same author without copying files; three other research tools by the same author share no code"></a></p>
<p align="center">Figure 3. Mplus, its documentation and the author's other projects (checked 2026-12-09)</p>

| Project | Relationship | Shared ground | Differences |
| --- | --- | --- | --- |
| Mplus (Muthén & Muthén) | Required program, separately licensed; not bundled and not affiliated | The five `model.inp` files are Mplus input; the estimates in Figure 1 come from Mplus 9 | This repository ships no Mplus program and no output files. The Python check never starts Mplus |
| [Mplus User's Guide](https://www.statmodel.com/ugexcerpts.shtml) | Reference for command semantics | The notes link to chapters 3 and 8, including examples 8.13–8.15 | Its example files are not redistributed; the examples here use invented variables and parameters |
| Five earlier repositories (private) | The same author's earlier material, made private on 2026-11-10 | The same five topics | None of their 111 files is copied; the notes, inputs and generator are new. See [PROVENANCE.md](PROVENANCE.md) |

Checked on 2026-12-09 at 02:13 Taipei time with the GitHub API: this repository has `fork: false` and no license file.

By the same author:

- [clauder-rstudio-workbench](https://github.com/lzhs1995/clauder-rstudio-workbench): an RStudio agent workbench with the ClaudeR connection, compareGroups tables and paired CMAverse mediation.
- [stata-workbench-shared-session](https://github.com/lzhs1995/stata-workbench-shared-session): a shared Stata runtime for people and agents.
- [thesis-refiner](https://github.com/lzhs1995/thesis-refiner): evidence-traced thesis refinement, with NotebookLM review of a frozen PDF and local verification.

## Citation

If Mplus Methods Notes contributes to published work, please cite it:

```text
Lu, R. Mplus Methods Notes [Computer software]. https://github.com/lzhs1995/mplus-methods-notes
```

```bibtex
@software{Lu_Mplus_Methods_Notes,
author = {Lu, Ruipeng},
title = {{Mplus Methods Notes}},
url = {https://github.com/lzhs1995/mplus-methods-notes}
}
```

GitHub's "Cite this repository" button in the sidebar produces the same APA and BibTeX entries from [CITATION.cff](CITATION.cff).

## Star History

[![Star History Chart](https://api.star-history.com/svg?repos=lzhs1995/mplus-methods-notes&type=Date)](https://star-history.com/#lzhs1995/mplus-methods-notes&Date)

No license file is included yet. See [provenance and licensing](PROVENANCE.md).
