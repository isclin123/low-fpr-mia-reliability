# Reproducing the Results

Run every command from the repository root. Most scripts add `analysis/src` to the import path themselves; for interactive use, set `export PYTHONPATH="$PWD/analysis/src:$PYTHONPATH"`.

The outputs of every step below are already committed under `analysis/results/` and `figures_tables/`, so each step can be checked on its own. Trained model files are not committed: the extra-trees and reference-centered checks in section 7 read the target models written by section 3, so run section 3 before them. All other steps work from the committed score arrays or retrain what they need.

## 1. Environment

```bash
python -m pip install -r analysis/requirements-lock.txt
```

`analysis/requirements.txt` lists the unpinned dependencies. The results were produced with Python 3.13.5, numpy 2.1.3, pandas 2.2.3, scikit-learn 1.6.1, scipy 1.15.3, matplotlib 3.10.0, seaborn 0.13.2, joblib 1.4.2, and xlrd 2.0.2. The audit-tool path below has been checked in a fresh virtual environment built from the lock file; the full grid rerun has not been checked on other platforms.

## 2. Audit tool on example scores (minutes)

The example score files in `analysis/examples/` hold 1,000 members and 1,000 non-members sampled from Credit Default random-forest scores of an earlier development run, which is not included. They are meant for testing the tool, not as paper evidence.

```bash
python analysis/run_audit_tool.py \
  --input analysis/examples/example_scores.npz \
  --input-format npz \
  --output-dir analysis/results/audit_tool_example_npz \
  --dataset credit_default --model random_forest \
  --n-bootstrap 25 --n-repeats 10 --sample-sizes 250 500 \
  --random-state 20260603

python analysis/run_audit_tool.py \
  --input analysis/examples/example_scores.csv \
  --input-format csv \
  --output-dir analysis/results/audit_tool_example_csv \
  --score-names neg_loss confidence neg_entropy modified_entropy \
  --membership-column membership \
  --dataset credit_default --model random_forest \
  --n-bootstrap 25 --n-repeats 10 --sample-sizes 250 500 \
  --random-state 20260603
```

The two runs should give identical AUC values.

## 3. Full grid: 5 datasets x 5 models (hours)

The cleaned arrays and splits in `data_processed/` are committed, so the grid can be rerun without the raw data. Add `--prepare-data` only if you have downloaded the raw files into `data_sources/` as described in `data_sources/data_sources.md`.

```bash
python analysis/run_experiment.py \
  --run-name expanded_tabular_stage1 \
  --datasets credit_default covertype adult_income bank_marketing diabetes_readmission \
  --models logistic_regression random_forest hist_gradient_boosting extra_trees small_mlp \
  --random-state 20260602 \
  --n-bootstrap 50 \
  --n-repeats 50 \
  --sample-sizes 250 500 1000 2000 5000
```

If the trained models already exist, add `--skip-train` to regenerate only scores, metrics, and subsampling outputs.

Main outputs:

- `analysis/results/expanded_tabular_stage1/metrics/main_metrics.csv`
- `analysis/results/expanded_tabular_stage1/metrics/confidence_intervals.csv` (50 bootstrap replicates)
- `analysis/results/expanded_tabular_stage1/subsampling/sample_size_sensitivity.csv`
- `analysis/results/expanded_tabular_stage1/subsampling/sample_size_repeats.csv`

## 4. Grid figures and sample-size requirements

```bash
python analysis/generate_expanded_outputs.py
```

Writes the heatmaps, the accuracy-gap plot, and the audit-size plots to `figures_tables/expanded/`, plus `figures_tables/expanded/expanded_model_comparison_summary.csv`.

## 5. Headline intervals with 1,000 bootstrap replicates

For each dataset-model pair, this recomputes intervals for the best-AUC score and the negative-loss score.

```bash
python analysis/run_final_ci_hardening.py \
  --source-run-name expanded_tabular_stage1 \
  --attack-score-subdir expanded_tabular_stage1/attack_scores \
  --summary-csv figures_tables/expanded/expanded_model_comparison_summary.csv \
  --stage1-ci-csv analysis/results/expanded_tabular_stage1/metrics/confidence_intervals.csv \
  --output-dir analysis/results/final_ci_hardening \
  --n-bootstrap 1000 \
  --confidence 0.95 \
  --random-state 20260603
```

Outputs: `selected_score_rows.csv` (37 rows), `hardened_confidence_intervals.csv` (111 intervals), and a comparison with the 50-replicate intervals.

Then build the summary tables:

```bash
python analysis/generate_final_tables.py
```

Writes `figures_tables/final_tables/` and `figures_tables/appendix_tables/`.

## 6. Tie-block analysis (paper Section 5.3, Table 5)

```bash
python analysis/tie_block_analysis.py
python analysis/make_table5.py
```

The first command recomputes all 200 low-FPR rows from the score arrays and writes `analysis/results/tie_block_analysis/`; the second prints the LaTeX rows of Table 5.

## 7. Appendix checks

Extra-trees checks (Appendix D):

```bash
python analysis/run_extratrees_sanity_check.py
```

Reference-centered scores (Appendix E). This trains 12 reference random forests per setting and then audits the three scores:

```bash
for dataset in credit_default adult_income; do
  out="analysis/results/reference_centered_scores/${dataset}_random_forest"

  python analysis/run_reference_centered_scores.py \
    --dataset "$dataset" \
    --model random_forest \
    --target-model-subdir expanded_tabular_stage1/models \
    --baseline-score-subdir expanded_tabular_stage1/attack_scores \
    --output-dir "$out" \
    --n-reference-models 12 \
    --reference-n-estimators 100 \
    --reference-train-fraction 0.5 \
    --min-holdout-references 3 \
    --min-reference-std 1e-6 \
    --random-state 20260602 \
    --n-jobs -1 \
    --max-iter 1000

  python analysis/run_audit_tool.py \
    --input "$out/score_arrays/reference_centered_scores.npz" \
    --input-format npz \
    --output-dir "$out/audit_tool" \
    --score-names ref_centered_neg_loss ref_logit_margin ref_z_logit_margin \
    --dataset "$dataset" \
    --model random_forest_reference_centered \
    --n-bootstrap 1000 \
    --n-repeats 200 \
    --sample-sizes 250 500 1000 2500 5000 10000 \
    --random-state 20260602
done
```

Label noise (Appendix F):

```bash
python analysis/run_label_uncertainty_check.py \
  --dataset credit_default \
  --model random_forest \
  --score-name neg_loss \
  --attack-score-subdir expanded_tabular_stage1/attack_scores \
  --output-dir analysis/results/label_uncertainty_check/credit_default_random_forest_neg_loss \
  --corruption-rates 0 0.005 0.01 0.02 0.05 \
  --n-repeats 200 \
  --sample-sizes 250 500 1000 2500 5000 10000 15000 \
  --random-state 20260602

for slug in 0p000 0p005 0p010 0p020 0p050; do
  python analysis/run_audit_tool.py \
    --input "analysis/results/label_uncertainty_check/credit_default_random_forest_neg_loss/score_arrays/neg_loss_label_corruption_${slug}.npz" \
    --input-format npz \
    --output-dir "analysis/results/label_uncertainty_check/credit_default_random_forest_neg_loss/audit_tool/corruption_${slug}" \
    --score-names neg_loss \
    --dataset credit_default \
    --model "random_forest_neg_loss_label_corruption_${slug}" \
    --n-bootstrap 1000 \
    --n-repeats 200 \
    --sample-sizes 250 500 1000 2500 5000 10000 \
    --random-state 20260602 \
    --skip-figures
done
```

Each corruption rate swaps the same number of member and non-member labels (75, 150, 300, and 750 of 15,000 for rates 0.5% to 5%).

Shadow-model score (Appendix G). This trains eight shadow random forests per dataset:

```bash
python analysis/run_shadow_score_check.py \
  --datasets credit_default adult_income \
  --model random_forest \
  --attack-score-subdir expanded_tabular_stage1/attack_scores \
  --output-dir analysis/results/shadow_score_check \
  --n-shadows 8 \
  --n-estimators 80 \
  --n-bootstrap 1000 \
  --n-repeats 200 \
  --sample-sizes 500 1000 2500 5000 10000 15000 20000 \
  --random-state 20260602
```

Tie rule (Appendix H):

```bash
python analysis/run_tie_rule_sensitivity.py
```

Split and seed (Appendix I). This retrains the target model five times for each of three settings:

```bash
python analysis/run_split_seed_sensitivity.py \
  --settings credit_default:random_forest:CD/RF \
             credit_default:extra_trees:CD/ET \
             adult_income:random_forest:Adult/RF \
  --seeds 20260602 20260603 20260604 20260605 20260606 \
  --score-names neg_loss \
  --n-estimators 200 \
  --n-jobs -1 \
  --max-iter 1000 \
  --batch-size 50000
```

## 8. Appendix figures

```bash
python analysis/generate_appendix_figures.py
python analysis/generate_appendix_summary_figures.py
```

Both read the committed check outputs and write to `figures_tables/appendix/`.

## 9. Quick check

```bash
python -m py_compile analysis/*.py analysis/src/mia_eval/*.py
```
