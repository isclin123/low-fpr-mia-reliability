# Figures and Tables

Each figure is saved as PNG, SVG, and PDF. File names follow the pipeline, not the paper's numbering; the map below links them.

## Figures

| Paper | File |
|---|---|
| Figure 1 | `expanded/expanded_best_auc_heatmap` |
| Figure 2 | `expanded/expanded_accuracy_gap_vs_best_auc` |
| Figure 3 | `expanded/expanded_neg_loss_low_fpr_heatmaps` |
| Figure 4 | `expanded/expanded_tpr001_width_by_audit_size` |
| Figure A1 | `appendix/reference_centered_score_compatibility` |
| Figure A2 | `appendix/label_uncertainty_degradation` |
| Figure A3 | `appendix/shadow_score_summary` |
| Figure A4 | `appendix/tie_rule_summary` |
| Figure A5 | `appendix/split_seed_summary` |

`expanded/expanded_auc_width_by_audit_size` (AUC interval width against audit size) is not in the paper.

## Tables

| Paper | File |
|---|---|
| Table 2 (datasets) | `final_tables/table1_dataset_split_summary` |
| Table 3 (model families) | `final_tables/table2_model_comparison`, `final_tables/table3_main_mia_metrics_hardened` |
| Table 4 (low-FPR intervals) | `final_tables/table3_main_mia_metrics_hardened` |
| Table 6 (false-positive budget) | `final_tables/table5_sample_size_warning_table`, `final_tables/table5b_minimum_nonmember_requirements` |
| Table 7 (subsampling) | `appendix_tables/appendix_table_a6_sample_size_repeats.csv` |
| Appendix B, Tables A3 and A5 | `appendix_tables/` (A1-A7 and `appendix_table_manifest`) |
| Appendix C, Table A6 | `appendix_tables/appendix_table_a4_stage1_vs_hardened_ci.csv` |

Table 5 (tie block) is in `analysis/results/tie_block_analysis/`, and the appendix check tables are in their folders under `analysis/results/`. In file names, "stage1" means the full grid with 50 bootstrap replicates and "hardened" means the 1,000-replicate intervals.
