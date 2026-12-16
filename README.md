# Capacity-Constrained Early Warning for U.S. Bank Failures

This research project evaluates how a fixed quarterly review budget changes the banks flagged before failure. The study compares three 25-slot watchlists using the same fitted failure probabilities. The rankings use failure risk alone, risk multiplied by national deposit volume, or risk multiplied by local deposit-market exposure.

The archived run covers U.S. insured depository institutions across the 50 states, the District of Columbia, and Puerto Rico. It combines FDIC BankFind records and Census geography and population data. The local exposure analysis uses recorded branch deposits. Its results describe a retrospective screening exercise with revised historical inputs.

## Archived results

The development-selected logistic model produced the following results at 25 slots per quarter. An eligible failure counts once per policy. A timely alert falls 91–365 days before failure.

| Failure period | Eligible failures | Risk alone | Risk × national deposits | Risk × local exposure |
| --- | ---: | ---: | ---: | ---: |
| 2014–2019 | 37 | 24 flagged / 72.5% exposure | 11 flagged / 67.6% exposure | 9 flagged / 70.6% exposure |
| 2020–2025 | 11 | 3 flagged / 16.2% exposure | 3 flagged / 46.2% exposure | 1 flagged / 12.8% exposure |

Exposure percentages refer to the share of archived eligible local deposit exposure covered by timely alerts. Under the primary model, risk-only review flagged more failures than the local weighting in both periods and covered slightly more local exposure. Comparisons across alternative forecast models vary. The recent event count and exposure concentration limit generalization. See the [primary results table](results/tables/Table_3_1_primary_policy_comparison.csv), [model sensitivity](results/tables/Supplement_model_policy_robustness.csv), and [review checklist](results/tables/Supplement_review_resolution_checklist.csv).

## Repository contents

| Path | Contents |
| --- | --- |
| [notebooks/bank-failure-watchlists.ipynb](notebooks/bank-failure-watchlists.ipynb) | Portable notebook with cleared outputs and supplementary reanalysis as the default. |
| [notebooks/bank-failure-watchlists.executed.ipynb](notebooks/bank-failure-watchlists.executed.ipynb) | Rutwik’s supplied Kaggle run, preserved byte for byte with inline outputs. |
| [results/](results/) | All 17 figure PDFs, 61 CSV tables including plot data, and selected audit files, ledgers and provenance. |
| [docs/data-sources.md](docs/data-sources.md) | Official dataset links, geography, date coverage and input requirements. |
| [docs/reproduction.md](docs/reproduction.md) | Local and Kaggle execution instructions and expected outputs. |
| [scripts/verify_results.py](scripts/verify_results.py) | Checks the repository tables against the event and quarterly ledgers and optionally verifies the entire archived run. |

## Run locally

Use a Python 3.12 or 3.13 environment. From the repository root:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python scripts/verify_results.py
jupyter lab
```

Open the portable notebook and run all cells. For supplementary reanalysis, the notebook finds the full results ZIP either in the sibling `release-assets` folder supplied with this package or in `artifacts/` after cloning. A full ZIP named `Bank_Failure_Watchlists_Updated_Results.zip` is intended for the repository’s GitHub Releases page. See the [reproduction guide](docs/reproduction.md) for explicit input and output settings.

The supplied results archive supports reanalysis from frozen predictions. A full source-to-model run requires the separate historical raw-source bundle from the original Kaggle run and its recorded source hashes. The public dataset links identify the providers. Current downloads can contain revised values.

## Citation and licensing

Use [CITATION.cff](CITATION.cff) to cite this project and
[docs/data-sources.md](docs/data-sources.md) to credit the source agencies.

The project code is licensed under the [MIT License](LICENSE).
Third-party source data retain their applicable terms.
See [NOTICE.md](NOTICE.md) for attribution details.
