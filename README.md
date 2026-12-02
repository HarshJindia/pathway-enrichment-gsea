# Ranked gene-set enrichment

Prepare deterministic, complete feature rankings for gene-set enrichment and run the optional fgsea multilevel workflow against a supplied gene-set collection.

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

## Interpretation and limitations

Do not truncate to nominally significant features before enrichment. The selected gene set universe and identifier coverage affect the result; synthetic ranking examples do not establish biological enrichment.

The Python example uses arbitrary identifiers and fixed random seeds; the tests check data integrity, not biological validation. The workflow is adapted from transferable analysis methods, with institution-specific code, sensitive metadata, and research datasets excluded.

[Back to the computational biology portfolio](https://github.com/HarshJindia)

## Development history

The underlying research workflow predates this public repository. Related original analysis scripts in the HPC source archive have recorded last-modified dates of **October 22, 2026**. The portable implementation, synthetic demonstration and documentation were prepared for public release on **December 2, 2026**. Git commits record the portfolio publication and refactoring rather than the dates of the original research. Archive timestamps indicate recorded source-file modification dates, not a complete version history.
