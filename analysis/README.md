# Analysis

Code for the experiments, the audit tool, and the appendix checks. Commands are in `../docs/REPRODUCE.md`.

## Library (`src/mia_eval/`)

| Module | Contents |
|---|---|
| `data.py` | Dataset loading, cleaning, and member/non-member splits |
| `models.py` | Target-model families and training |
| `attacks.py` | Negative loss, confidence, negative entropy, and modified-entropy scores |
| `metrics.py` | AUC and the tie-aware low-FPR operating point |
| `bootstrap.py`, `intervals.py` | Stratified bootstrap and fixed-threshold Wilson intervals |
| `subsampling.py` | Balanced audit-size subsampling and tail-budget warnings |
| `experiments.py` | Full-grid runner |
| `audit_tool.py` | Score-array audit tool (CLI: `run_audit_tool.py`) |
| `calibration.py` | Platt and isotonic calibration helpers |

## Scripts

| Script | Purpose |
|---|---|
| `run_experiment.py` | Full 5 x 5 grid: train targets, extract scores, compute metrics and subsampling |
| `run_audit_tool.py` | Audit any member/non-member score arrays |
| `run_final_ci_hardening.py` | 1,000-replicate bootstrap intervals for the headline rows |
| `generate_expanded_outputs.py` | Grid figures and model-comparison summary |
| `generate_final_tables.py` | Summary and appendix tables |
| `tie_block_analysis.py`, `make_table5.py` | Tie-block analysis and Table 5 rows |
| `run_extratrees_sanity_check.py` | Extra-trees leakage and saturation checks |
| `run_reference_centered_scores.py` | Reference-centered score check |
| `run_shadow_score_check.py` | Shadow-model likelihood-ratio score check |
| `run_tie_rule_sensitivity.py` | Strict, randomized, and inclusive tie rules |
| `run_split_seed_sensitivity.py` | Repeated splits and seeds |
| `run_label_uncertainty_check.py` | Symmetric audit-label corruption |
| `generate_appendix_figures.py`, `generate_appendix_summary_figures.py` | Appendix figures |

## Other folders

- `results/`: generated outputs; see `results/README.md`.
- `configs/`: grid configuration.
- `docs/`: audit-tool usage, output schema, and interpretation guide.
- `examples/`: small example score files for testing the audit tool.
