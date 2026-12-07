# Ranked gene-set enrichment

This workflow prepares ranked gene lists for GSEA. The optional R script runs fgsea multilevel using the supplied pathway collection.

![Synthetic example](examples/output/overview.svg)

*Illustrative synthetic results only; no private research data or unpublished findings.*

## Repository contents

- `ranking.py`: reusable analysis functions
- `run_demo.py`: deterministic synthetic demonstration
- `examples/output/`: generated example figure and tables
- `tests/`: validation of important edge cases
- `R/`: optional R workflows

## Quick start

```bash
git clone https://github.com/HarshJindia/pathway-enrichment-gsea.git
cd pathway-enrichment-gsea
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m unittest discover -s tests -v
python run_demo.py
```

## Inputs and outputs

A differential-expression table with unique feature identifiers, log2 fold changes and P values. The R script takes a `gene,score` table and gene-set membership `pathway,gene`.

The optional `R/preranked_gsea.R` template requires Bioconductor fgsea. R execution is not verified here; the Python input ranking and example are tested.

## Ranking the genes

The ranking includes all eligible features, not just genes with significant P values. Enrichment depends on the pathway collection and how well its gene identifiers match the input. The example is simulated.

The fixed synthetic example and tests check the ranking and input tables. No unpublished data or institution-specific code is included.

[Back to the computational biology portfolio](https://github.com/HarshJindia)

## Source notes

This example was adapted from earlier HPC workflows and uses public or simulated inputs. The [source history](historical-source/README.md) records the original file timestamps; Git commits record the public release.
