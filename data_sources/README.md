# Data Sources

Raw dataset files are not included in this repository.

- `data_sources.md`: source URLs, DOIs, access dates, file sizes, and SHA-256 checksums for each dataset, with the folder where `analysis/src/mia_eval/data.py` expects the raw files.
- `dataset_selection.md`: why these five datasets were chosen.

The cleaned arrays in `../data_processed/` are enough to rerun every experiment. Download the raw files only if you want to rerun preprocessing (`run_experiment.py --prepare-data`).
