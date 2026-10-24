# Reporting-Practice Audit

Coding matrix behind Appendix A of the paper (Tables A1 and A2).

Eleven core and evaluation-reliability membership-inference papers were coded by hand on six reporting fields:

| Column | Field |
|---|---|
| `audit_sample_sizes` | Member and non-member audit sizes |
| `low_fpr_interval` | An uncertainty interval for a low-FPR metric |
| `threshold_tie_handling` | How the threshold is chosen and ties are counted |
| `sample_size_sensitivity` | How results change with audit or model count |
| `false_positive_budget` | A warning tied to the expected number of false positives |
| `reusable_protocol` | A reusable reporting procedure for supplied score arrays |

Codes: `Y` reported for the audited purpose; `P` partial or adjacent reporting; `N` not found.

This is a convenience sample, not a systematic review, and it does not measure prevalence across the literature.
