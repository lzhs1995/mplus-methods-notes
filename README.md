# Mplus Methods Notes · Mplus 方法筆記

**English** · [繁體中文](README.zh-TW.md)

A small collection of teaching notes and synthetic Mplus examples for mediation, moderation, latent transition analysis, mover–stayer models, and multiple-group LTA. Maintained by Ruipeng LU.

This is a curated learning resource, not an empirical replication package. All example data are generated from fixed random seeds. No survey microdata, unpublished manuscripts, fitted research outputs, or original repository histories are included.

| Topic | Guide | Synthetic example |
|---|---|---|
| Mediation | [Indirect effects](notes/mediation.md) | [Linear mediation](examples/mediation/model.inp) |
| Moderation | [Interactions](notes/moderation.md) | [Observed product term](examples/moderation/model.inp) |
| LTA | [States and transitions](notes/lta.md) | [Two waves, two classes](examples/lta/model.inp) |
| Mover–stayer LTA | [Stable and changing subpopulations](notes/mover-stayer.md) | [Three waves, two states](examples/mover-stayer/model.inp) |
| Multiple-group LTA | [Group comparisons](notes/multiple-group.md) | [Known groups with distinct transitions](examples/multiple-group/model.inp) |

[Follow five Mplus examples using synthetic data](https://www.youtube.com/watch?v=r0wtwrbc3PQ), from reading an indirect effect and an interaction coefficient to comparing transition probabilities across latent classes.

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

## How this collection relates to the original repositories

The older `Mediation`, `Moderation`, `LTA-report`, `Mover-stayer-LTA`, and `Multiple-group-LTA` repositories are preserved privately. The first mostly held fitted output; `Moderation` held only a short README; the LTA repositories mixed model input, data, output, and writing. This collection reorganizes the topics and supplies new illustrative examples rather than exposing those original materials. See [provenance and licensing](PROVENANCE.md).

## References

Use the official [Mplus User's Guide](https://www.statmodel.com/ugexcerpts.shtml) for command semantics and supported model specifications. The guides below link to the relevant official chapters. Mplus is a separate commercial product; this repository is not affiliated with its authors.
