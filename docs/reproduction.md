# Reproduction guide

## Inspect and verify the archived results

The CSVs and PDFs under `results/` can be inspected without running the notebook. The complete results ZIP contains the original run manifest, every figure and table, the full prediction ledgers, checkpoints and extended audit files. Use the standard-library checker from the repository root.

```bash
python scripts/verify_results.py
python scripts/verify_results.py --archive ../release-assets/Bank_Failure_Watchlists_Updated_Results.zip
```

After cloning, download the release asset and use its actual path as the argument. Compare its SHA-256 with the provided `SHA256SUMS`. Serialized model checkpoints are in the release archive for provenance. Use trusted artifacts when loading checkpoint formats such as Joblib and PyTorch.

## Reanalyse frozen predictions

Install `requirements.txt` and open `notebooks/bank-failure-watchlists.ipynb` in Jupyter. Its default `supplement` mode imports the full archived ZIP, checks member hashes, reconstructs the primary watchlists, validates archived forecast metrics, and reruns the supplementary analyses that use frozen predictions. The run writes its own figures, CSVs, and ZIP. Allow a few GB of working space for extraction and copied outputs.

To run headlessly with an explicit input path from the repository root:

```bash
mkdir -p runs
export WATCHLISTS_RESULTS=/absolute/path/to/Bank_Failure_Watchlists_Updated_Results.zip
export WATCHLISTS_OUTPUT_ROOT="$PWD/runs/supplement"
jupyter nbconvert --to notebook --execute \
  --ExecutePreprocessor.timeout=-1 \
  --output-dir="$PWD/runs" --output supplementary-executed.ipynb \
  notebooks/bank-failure-watchlists.ipynb
```

A fresh supplement run writes to `runs/supplement/` by default, with the ZIP in its parent. On Kaggle, attach the full archive or an extracted results dataset as input, open the portable notebook and Run All. It uses `/kaggle/input` for discovery and `/kaggle/working/supplement` for outputs. Select a CPU runtime. If several candidate results inputs are attached, set `WATCHLISTS_RESULTS` before the configuration cell to the precise ZIP or extracted folder.

## Audit or retrain from the frozen source snapshot

These modes require the **separate historical source bundle from the original Kaggle session**. It was absent from the delivery inputs. Arrange one input root with the following layout:

```text
inputs/
├── frozen-source/cache/raw/fdic_financial_schema.yaml
├── frozen-source/cache/raw/...
└── reference/metadata/source_lineage.csv
```

Use the supplied `results/metadata/source_lineage.csv` as the single reference receipt. The source bundle must be extracted with its internal `cache/raw/` hierarchy intact. Keep any audited correction files that accompanied the original snapshot. The notebook verifies the recorded hashes. If Kaggle has separately extracted the nested Census county ZIP, the notebook may retrieve its original bytes and compare its hash. Leave `FROZEN_SOURCES_ONLY` enabled for the historical run. The adapter expects the extracted snapshot even when current public endpoints are reachable.

Install `requirements-research.txt`, set `WATCHLISTS_INPUT_ROOT` to the input root, set `WATCHLISTS_MODE=audit` and run the portable notebook. Inspect the event inventory, geographic checks and source reconciliation. After confirming the audit, set `WATCHLISTS_MODE=research` and `WATCHLISTS_RECONCILED=1`, use the same explicit `WATCHLISTS_OUTPUT_ROOT`, restart the kernel and run all cells. An original Kaggle session with its source cache can use the executed notebook’s original preserve mode to export that cache.

The archived environment is recorded in `results/metadata/environment.json`. The requirement ranges provide a runnable environment for new sessions. Exact cross-platform numerical agreement is a separate comparison. Source-dependent supplementary outputs can differ between replay and retraining because supplement mode works from frozen predictions. The notebook’s interpretation and review checklist record those limits.
