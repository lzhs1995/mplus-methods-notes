<div align="center">

<img src="assets/logo.svg" alt="Mplus Methods Notes logo: the three nodes of a mediation model" width="80">

# Mplus Methods Notes · Mplus 方法筆記

**Teaching notes and fixed-seed synthetic Mplus examples for mediation, moderation, latent transition analysis, mover–stayer and multiple-group LTA; a learning resource, not a replication package.**

![Python 3.10+, standard library only](https://img.shields.io/badge/Python-3.10%2B_standard_library-356484)
![Mplus: your own licensed copy](https://img.shields.io/badge/Mplus-your_own_licensed_copy-555)

English · [繁體中文](README.zh-TW.md)

[Watch the demo](#demo) · [Run the examples](#run-the-examples) · [What this is not](#boundaries) · [Check](#check)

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

`scripts/validate_examples.py` prints a JSON summary. On 2026-12-05 it reported:

```json
{
  "status": "PASS",
  "synthetic_examples": 5,
  "rows_each": 1200,
  "deterministic": true,
  "local_links_checked": 33,
  "mplus_estimation": "NOT_RUN"
}
```

`NOT_RUN` means the script does not start Mplus. The repository has no CI workflow, so run this check yourself after changing an example or a link.

## How this collection relates to the original repositories

The older `Mediation`, `Moderation`, `LTA-report`, `Mover-stayer-LTA`, and `Multiple-group-LTA` repositories are preserved privately. The first mostly held fitted output; `Moderation` held only a short README; the LTA repositories mixed model input, data, output, and writing. This collection reorganizes the topics and supplies new illustrative examples rather than exposing those original materials. See [provenance and licensing](PROVENANCE.md).

## References

Use the official [Mplus User's Guide](https://www.statmodel.com/ugexcerpts.shtml) for command semantics and supported model specifications. The guides below link to the relevant official chapters. Mplus is a separate commercial product; this repository is not affiliated with its authors.

## Related projects

- [clauder-rstudio-workbench](https://github.com/lzhs1995/clauder-rstudio-workbench): an RStudio agent workbench with the ClaudeR connection, compareGroups tables and paired CMAverse mediation.
- [stata-workbench-shared-session](https://github.com/lzhs1995/stata-workbench-shared-session): a shared Stata runtime for people and agents.
- [thesis-refiner](https://github.com/lzhs1995/thesis-refiner): evidence-traced thesis refinement, with NotebookLM review of a frozen PDF and local verification.

No license file is included yet. See [provenance and licensing](PROVENANCE.md).
