<p align="right">
  <a href="./README.md"><img alt="English" src="https://img.shields.io/badge/Language-English-blue"></a>
  <a href="./README.zh-CN.md"><img alt="中文" src="https://img.shields.io/badge/%E8%AF%AD%E8%A8%80-%E4%B8%AD%E6%96%87-green"></a>
</p>

# Finite-Sample Reliability of Low-FPR Membership Inference Audits

Sicheng Yi, Binghamton University, October 2026.

Membership inference attacks are summarized by the true-positive rate at a low false-positive rate, such as TPR@0.1%FPR. This project treats that number as a finite-sample estimate and asks what it estimates and how precisely. It provides a reporting protocol (tie-aware operating point, stratified bootstrap intervals that re-select the threshold, a false-positive-budget diagnostic `n_N * alpha`, and audit-size subsampling), released as an audit tool that takes member and non-member score arrays from any attack.

Main findings on 25 tabular dataset-model settings:

- Changing only the tie rule moves TPR@0.1%FPR for the same scores from 0 to 0.365 to 0.999.
- In all 40 random-forest and extra-trees rows at 0.1% FPR, no score lies above the threshold, so the reported TPR equals `alpha * a / b`, the likelihood ratio of the top block of tied scores. One such value rests on 41 non-member records.
- In that regime, conditional Wilson intervals differ from the bootstrap by factors of 0.10 to 15.5, while a delta-method formula based on the tied counts matches it.

## Repository layout

```text
analysis/
  src/mia_eval/     library: data loading, models, attack scores, metrics, intervals, audit tool
  run_*.py          experiment and check scripts
  generate_*.py     figure and table generation
  results/          generated outputs (score arrays, metrics, intervals, checks)
  configs/ docs/ examples/
data_processed/     cleaned arrays and member/non-member splits for the five datasets
data_sources/       dataset provenance (raw files are not redistributed)
figures_tables/     figures and tables used in the paper
docs/REPRODUCE.md   commands to reproduce every result
```

## Quick start

```bash
python -m pip install -r analysis/requirements-lock.txt

python analysis/run_audit_tool.py \
  --input analysis/examples/example_scores.npz \
  --input-format npz \
  --output-dir quickstart_output \
  --n-bootstrap 25 --n-repeats 10 --sample-sizes 250 500
```

The output folder then contains point metrics, bootstrap and Wilson intervals, subsampling summaries, tail-budget warnings, diagnostic figures, and a text summary (`run_summary.md`).

To audit your own attack, save member and non-member scores (larger means more member-like) as `member_<score>` / `nonmember_<score>` arrays in an `.npz` file or as a CSV with a membership column. See `analysis/docs/audit_tool_usage.md`.

## Data and licence

The five datasets are public (UCI Machine Learning Repository; Covertype via scikit-learn). Raw files are not redistributed; `data_sources/data_sources.md` lists sources, access dates, and checksums. Cleaned arrays and splits under `data_processed/` are included for reproducibility and remain subject to the upstream terms.

Code is released under the MIT License (`LICENSE`). Generated figures, tables, and documentation are released under CC BY 4.0. See `NOTICE.md`.

## Citation

Yi, Sicheng. Finite-Sample Reliability of Low-FPR Membership Inference Audits, 2026. https://github.com/isclin123/low-fpr-mia-reliability
