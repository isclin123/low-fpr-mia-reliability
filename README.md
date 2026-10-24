<p align="right">
  <a href="./README.md"><img alt="English" src="https://img.shields.io/badge/Language-English-blue"></a>
  <a href="./README.zh-CN.md"><img alt="中文" src="https://img.shields.io/badge/%E8%AF%AD%E8%A8%80-%E4%B8%AD%E6%96%87-green"></a>
</p>

# Finite-Sample Reliability of Low-FPR Membership Inference Audits

Sicheng Yi, Binghamton University. Working paper, October 2026.

**Paper:** [`paper/finite-sample-reliability-low-fpr-mia-audits.pdf`](paper/finite-sample-reliability-low-fpr-mia-audits.pdf)

Membership inference attacks are summarized by the true-positive rate at a low false-positive rate, such as TPR@0.1%FPR. This project treats that number as a finite-sample estimate and asks what it estimates and how precisely. It provides a reporting protocol (tie-aware operating point, stratified bootstrap intervals that re-select the threshold, a false-positive-budget diagnostic `n_N * alpha`, and audit-size subsampling), released as an audit tool that takes member and non-member score arrays from any attack.

Main findings on 25 tabular dataset-model settings:

- Changing only the tie rule moves TPR@0.1%FPR for the same scores from 0 to 0.365 to 0.999.
- In all 40 random-forest and extra-trees rows at 0.1% FPR, no score lies above the threshold, so the reported TPR equals `alpha * a / b`, the likelihood ratio of the top block of tied scores. One such value rests on 41 non-member records.
- In that regime, conditional Wilson intervals differ from the bootstrap by factors of 0.10 to 15.5, while a delta-method formula based on the tied counts matches it.

## Repository layout

```text
paper/              the paper (PDF)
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

## Where each result comes from

| Paper | Script | Output |
|---|---|---|
| Table 2 (datasets) | `analysis/generate_final_tables.py` | `figures_tables/final_tables/table1_dataset_split_summary.*` |
| Table 3, Figures 1-2 (model families) | `analysis/run_experiment.py`, `analysis/generate_expanded_outputs.py` | `analysis/results/expanded_tabular_stage1/`, `figures_tables/expanded/` |
| Table 4, Figure 3 (low-FPR intervals) | `analysis/run_final_ci_hardening.py` | `analysis/results/final_ci_hardening/` |
| Table 5 (tie block) | `analysis/tie_block_analysis.py`, `analysis/make_table5.py` | `analysis/results/tie_block_analysis/` |
| Tables 6-7, Figure 4 (audit size) | `analysis/run_experiment.py`, `analysis/generate_final_tables.py` | `figures_tables/final_tables/`, `figures_tables/appendix_tables/` |
| Appendix A (reporting audit) | hand-coded | `analysis/results/reporting_practice_audit/` |
| Appendices B-C (outputs, bootstrap widths) | `analysis/generate_final_tables.py` | `figures_tables/appendix_tables/` |
| Appendix D (extra-trees checks) | `analysis/run_extratrees_sanity_check.py` | `analysis/results/extratrees_sanity_check/` |
| Appendix E (reference-centered scores) | `analysis/run_reference_centered_scores.py` | `analysis/results/reference_centered_scores/` |
| Appendix F (label noise) | `analysis/run_label_uncertainty_check.py` | `analysis/results/label_uncertainty_check/` |
| Appendix G (shadow-model score) | `analysis/run_shadow_score_check.py` | `analysis/results/shadow_score_check/` |
| Appendix H (tie rule) | `analysis/run_tie_rule_sensitivity.py` | `analysis/results/tie_rule_sensitivity/` |
| Appendix I (split and seed) | `analysis/run_split_seed_sensitivity.py` | `analysis/results/split_seed_sensitivity/` |
| Appendix figures | `analysis/generate_appendix_figures.py`, `analysis/generate_appendix_summary_figures.py` | `figures_tables/appendix/` |

Two run names come from the pipeline: `expanded_tabular_stage1` is the full grid with 50 bootstrap replicates, and `final_ci_hardening` holds the 1,000-replicate intervals used for the headline rows. The table file numbers in `figures_tables/` follow the pipeline, not the paper.

Full commands, including the complete grid rerun, are in [`docs/REPRODUCE.md`](docs/REPRODUCE.md).

## Data and licence

The five datasets are public (UCI Machine Learning Repository; Covertype via scikit-learn). Raw files are not redistributed; `data_sources/data_sources.md` lists sources, access dates, and checksums. Cleaned arrays and splits under `data_processed/` are included for reproducibility and remain subject to the upstream terms.

Code is released under the MIT License (`LICENSE`). Generated figures, tables, and documentation are released under CC BY 4.0. See `NOTICE.md`.

## Citation

Yi, Sicheng. Finite-Sample Reliability of Low-FPR Membership Inference Audits. Working paper, 2026. https://github.com/isclin123/low-fpr-mia-reliability
