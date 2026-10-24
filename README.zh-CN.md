<p align="right">
  <a href="./README.md"><img alt="English" src="https://img.shields.io/badge/Language-English-blue"></a>
  <a href="./README.zh-CN.md"><img alt="中文" src="https://img.shields.io/badge/%E8%AF%AD%E8%A8%80-%E4%B8%AD%E6%96%87-green"></a>
</p>

# 低误报率成员推断审计的有限样本可靠性

Sicheng Yi，Binghamton University。Working paper，2026 年 10 月。

**论文：** [`paper/finite-sample-reliability-low-fpr-mia-audits.pdf`](paper/finite-sample-reliability-low-fpr-mia-audits.pdf)

成员推断攻击（MIA）的强度通常用低误报率下的真阳性率来概括，例如 TPR@0.1%FPR。本项目把这个数字当作有限样本估计，研究它到底估计的是什么、精度有多高。项目给出一套报告协议：考虑并列分数（tie）的工作点、每次重抽样都重新选阈值的分层 bootstrap 区间、假阳性预算诊断量 `n_N * alpha`，以及审计样本量子抽样。协议实现为一个审计工具，输入任意攻击产生的成员/非成员分数数组即可使用。

在 25 个表格数据集-模型组合上的主要发现：

- 只改变并列分数的处理规则，同一组分数的 TPR@0.1%FPR 就会从 0 变到 0.365 再到 0.999。
- 在 0.1% FPR 下，全部 40 行随机森林和 extra-trees 结果都没有任何分数高于阈值，报告的 TPR 等于 `alpha * a / b`，即最高并列分数块的似然比。其中一个值只依赖 41 条非成员记录。
- 在这种情况下，条件 Wilson 区间宽度与 bootstrap 相差 0.10 到 15.5 倍，而基于并列计数的 delta 方法公式与 bootstrap 一致。

## 仓库结构

```text
paper/              论文 PDF
analysis/
  src/mia_eval/     代码库：数据加载、模型、攻击分数、指标、区间、审计工具
  run_*.py          实验和检查脚本
  generate_*.py     生成图表
  results/          生成的输出（分数数组、指标、区间、各项检查）
  configs/ docs/ examples/
data_processed/     五个数据集的清洗后数组和成员/非成员划分
data_sources/       数据来源说明（不再分发原始文件）
figures_tables/     论文中使用的图和表
docs/REPRODUCE.md   复现全部结果的命令
```

## 快速开始

```bash
python -m pip install -r analysis/requirements-lock.txt

python analysis/run_audit_tool.py \
  --input analysis/examples/example_scores.npz \
  --input-format npz \
  --output-dir quickstart_output \
  --n-bootstrap 25 --n-repeats 10 --sample-sizes 250 500
```

输出目录里包含点估计、bootstrap 和 Wilson 区间、子抽样汇总、尾部预算警告、诊断图和文字总结（`run_summary.md`）。

要审计自己的攻击，把成员和非成员分数（越大越像成员）存成 `.npz` 文件中的 `member_<score>` / `nonmember_<score>` 数组，或带 membership 列的 CSV。用法见 `analysis/docs/audit_tool_usage.md`。

## 各项结果的来源

| 论文 | 脚本 | 输出 |
|---|---|---|
| 表 2（数据集） | `analysis/generate_final_tables.py` | `figures_tables/final_tables/table1_dataset_split_summary.*` |
| 表 3、图 1-2（模型族） | `analysis/run_experiment.py`、`analysis/generate_expanded_outputs.py` | `analysis/results/expanded_tabular_stage1/`、`figures_tables/expanded/` |
| 表 4、图 3（低 FPR 区间） | `analysis/run_final_ci_hardening.py` | `analysis/results/final_ci_hardening/` |
| 表 5（并列分数块） | `analysis/tie_block_analysis.py`、`analysis/make_table5.py` | `analysis/results/tie_block_analysis/` |
| 表 6-7、图 4（审计样本量） | `analysis/run_experiment.py`、`analysis/generate_final_tables.py` | `figures_tables/final_tables/`、`figures_tables/appendix_tables/` |
| 附录 A（报告实践审查） | 人工编码 | `analysis/results/reporting_practice_audit/` |
| 附录 B-C（输出索引、bootstrap 宽度） | `analysis/generate_final_tables.py` | `figures_tables/appendix_tables/` |
| 附录 D（extra-trees 检查） | `analysis/run_extratrees_sanity_check.py` | `analysis/results/extratrees_sanity_check/` |
| 附录 E（reference-centered 分数） | `analysis/run_reference_centered_scores.py` | `analysis/results/reference_centered_scores/` |
| 附录 F（标签噪声） | `analysis/run_label_uncertainty_check.py` | `analysis/results/label_uncertainty_check/` |
| 附录 G（影子模型分数） | `analysis/run_shadow_score_check.py` | `analysis/results/shadow_score_check/` |
| 附录 H（并列规则） | `analysis/run_tie_rule_sensitivity.py` | `analysis/results/tie_rule_sensitivity/` |
| 附录 I（划分与种子） | `analysis/run_split_seed_sensitivity.py` | `analysis/results/split_seed_sensitivity/` |
| 附录图 | `analysis/generate_appendix_figures.py`、`analysis/generate_appendix_summary_figures.py` | `figures_tables/appendix/` |

有两个运行名沿用了流水线里的叫法：`expanded_tabular_stage1` 是使用 50 次 bootstrap 的完整网格，`final_ci_hardening` 是主要结果行使用的 1,000 次 bootstrap 区间。`figures_tables/` 中表格文件的编号沿用流水线，与论文的表号不对应。

完整命令（包括整个网格的重跑）见 [`docs/REPRODUCE.md`](docs/REPRODUCE.md)。

## 数据和许可

五个数据集都是公开数据（UCI Machine Learning Repository；Covertype 通过 scikit-learn 获取）。仓库不分发原始文件；来源、访问日期和校验值见 `data_sources/data_sources.md`。`data_processed/` 中的清洗后数组和划分仅用于复现，仍受上游数据条款约束。

代码使用 MIT License（`LICENSE`）。生成的图、表和文档按 CC BY 4.0 复用。详见 `NOTICE.md`。

## 引用

Yi, Sicheng. Finite-Sample Reliability of Low-FPR Membership Inference Audits. Working paper, 2026. https://github.com/isclin123/low-fpr-mia-reliability
