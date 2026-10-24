<p align="right">
  <a href="./README.md"><img alt="English" src="https://img.shields.io/badge/Language-English-blue"></a>
  <a href="./README.zh-CN.md"><img alt="中文" src="https://img.shields.io/badge/%E8%AF%AD%E8%A8%80-%E4%B8%AD%E6%96%87-green"></a>
</p>

# Finite-Sample Reliability of Low-FPR Membership Inference Audits

Paper: [`paper/finite-sample-reliability-low-fpr-mia-audits.pdf`](paper/finite-sample-reliability-low-fpr-mia-audits.pdf) (working paper, October 2026)

Author: Sicheng Yi, Binghamton University

This repository supports the paper "Finite-Sample Reliability of Low-FPR Membership Inference Audits". It contains the project-authored code, reproduction commands, lightweight processed/split arrays, score arrays, final derived tables, figure source outputs, appendix-check outputs, and manuscript-support documentation needed to inspect the reported finite-sample low-FPR membership-inference audit results.

## Scope

The repository is a reproducibility package for the paper, not a redistribution of the original third-party raw datasets. The October 2026 tie-block analysis (Section 5.3 and Table 5 of the paper) is in `analysis/tie_block_analysis.py`.

Included materials:

- analysis code and reusable score-array audit tooling under `analysis/`;
- dependency files, smoke examples, configs, and reproduction commands;
- cleaned/split arrays and metadata under `data_processed/`;
- main expanded-grid score arrays, metrics, confidence intervals, subsampling outputs, and sample-size requirement summaries, excluding trained model caches;
- final main tables, appendix tables, expanded figures, Q1 appendix figures, diagnostics, and figure captions under `figures_tables/`;
- Q1 reference-centered score, bounded shadow-model score, tie-rule, split/seed, label-uncertainty, ExtraTrees sanity, and final CI hardening outputs;
- the current paper PDF under `paper/`, and the June 2026 manuscript PDF/TeX under `release/manuscript_package/` for traceability.

Excluded materials:

- raw third-party dataset files from UCI or scikit-learn;
- trained model cache files under `analysis/results/*/models/`, which are large and regenerable from documented commands;
- transient build files, Python caches, and local temporary files.
- packaged submission zip files.

## Reproduction Entry Points

Start with:

- `release/reproducibility_package/README.md`
- `release/reproducibility_package/environment.md`
- `release/reproducibility_package/commands.md`
- `release/reproducibility_package/data_and_outputs_manifest.md`

The main command file documents the fast smoke path, expanded tabular run, final confidence-interval hardening, final table/figure generation, reference-centered compatibility check, bounded shadow-model score-array check, tie-rule sensitivity check, split/seed sensitivity check, and label-uncertainty check.

## Data and Licence Notes

The original raw datasets are public third-party datasets and should be obtained and cited through their source repositories. This archive does not claim a new licence over those raw datasets or over upstream dataset content. Processed/split arrays are included only to support reproducibility and remain subject to upstream dataset terms where applicable.

Project-authored code is released under the MIT License. Project-authored documentation, generated figures, tables, manifests, and figure/table source data are released under CC BY 4.0 unless a file states otherwise. See `NOTICE.md`, `LICENSE_MIT.txt`, and the release notes for details.

## Citation

If you use this code or the paper, please cite:

Yi, Sicheng. Finite-Sample Reliability of Low-FPR Membership Inference Audits. Working paper, 2026. https://github.com/isclin123/low-fpr-mia-reliability
