"""Top-tie-block analysis for manuscript v2 (Section 5.3, Table 5).

For every dataset/model/score row of the expanded grid, this script recomputes
the tie-aware low-FPR operating point from the released score arrays and
records the structure of the tie block at the selected threshold:

  a = member fraction tied at the threshold
  b = non-member fraction tied at the threshold
  member_above, nonmember_above = fractions strictly above the threshold

A row is in the *interpolation regime* when no score lies above the threshold:
the threshold is the largest observed score, and the tie-aware TPR equals
alpha * a / b.

For the canonical negative-loss tree-ensemble rows it also compares the
fixed-threshold Wilson width, the 1,000-replicate bootstrap width, and the
delta-method width for TPR = alpha * a / b.

Usage, from the repository root:
    python analysis/tie_block_analysis.py
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

import numpy as np
import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[1]
SRC_DIR = PROJECT_ROOT / "analysis" / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from mia_eval.data import default_project_root
from mia_eval.experiments import FPR_LEVELS, load_score_arrays, metric_label_for_fpr
from mia_eval.intervals import fixed_threshold_tpr_wilson_interval
from mia_eval.metrics import operating_point_at_fpr


DATASETS = ("credit_default", "covertype", "adult_income", "bank_marketing", "diabetes_readmission")
MODELS = ("logistic_regression", "random_forest", "hist_gradient_boosting", "extra_trees", "small_mlp")
SCORES = ("neg_loss", "confidence", "neg_entropy", "modified_entropy")
TREE_MODELS = {"random_forest", "extra_trees"}


def tie_block_row(
    *,
    dataset: str,
    model: str,
    score: str,
    member_scores: np.ndarray,
    nonmember_scores: np.ndarray,
    alpha: float,
) -> dict[str, object]:
    op = operating_point_at_fpr(member_scores, nonmember_scores, alpha)
    tau = op["threshold"]
    fm_gt, fn_gt = float(np.mean(member_scores > tau)), float(np.mean(nonmember_scores > tau))
    a, b = float(np.mean(member_scores == tau)), float(np.mean(nonmember_scores == tau))
    return {
        "dataset": dataset,
        "model": model,
        "attack_score": score,
        "target_fpr": alpha,
        "tpr": op["tpr"],
        "tie_fraction": op["tie_fraction"],
        "member_above": fm_gt,
        "nonmember_above": fn_gt,
        "member_tied": a,
        "nonmember_tied": b,
        "n_members": len(member_scores),
        "n_nonmembers": len(nonmember_scores),
        "member_tied_count": int(round(a * len(member_scores))),
        "nonmember_tied_count": int(round(b * len(nonmember_scores))),
        "interpolation_regime": fm_gt == 0 and fn_gt == 0 and b > 0,
        "tied_likelihood_ratio": a / b if b > 0 else np.nan,
    }


def run_analysis(args: argparse.Namespace) -> pd.DataFrame:
    project_root = args.project_root.resolve()
    output_dir = (project_root / args.output_dir).resolve() if not args.output_dir.is_absolute() else args.output_dir
    output_dir.mkdir(parents=True, exist_ok=True)
    hardened = pd.read_csv(project_root / args.hardened_ci)

    rows = []
    for dataset in DATASETS:
        for model in MODELS:
            arrays, _ = load_score_arrays(
                project_root,
                dataset=dataset,
                model=model,
                attack_score_subdir=args.attack_score_subdir,
            )
            for score in SCORES:
                sm = np.asarray(arrays[f"member_{score}"], dtype=float)
                sn = np.asarray(arrays[f"nonmember_{score}"], dtype=float)
                for alpha in FPR_LEVELS:
                    row = tie_block_row(
                        dataset=dataset,
                        model=model,
                        score=score,
                        member_scores=sm,
                        nonmember_scores=sn,
                        alpha=alpha,
                    )
                    if score == "neg_loss" and model in TREE_MODELS:
                        w = fixed_threshold_tpr_wilson_interval(sm, sn, alpha)
                        h = hardened[
                            (hardened.dataset == dataset)
                            & (hardened.model == model)
                            & (hardened.attack_score == score)
                            & (hardened.metric == metric_label_for_fpr("TPR", alpha))
                        ].iloc[0]
                        row.update(
                            wilson_lower=w["ci_lower"],
                            wilson_upper=w["ci_upper"],
                            bootstrap_lower=h.ci_lower,
                            bootstrap_upper=h.ci_upper,
                        )
                    rows.append(row)

    df = pd.DataFrame(rows)
    df.to_csv(output_dir / "tie_block_all_rows.csv", index=False)

    summary = df.groupby(["model", "target_fpr"]).interpolation_regime.agg(["sum", "count"])
    summary.to_csv(output_dir / "tie_block_regime_counts.csv")
    print(summary)

    trees = df[df.wilson_lower.notna()].copy()
    trees["wilson_width"] = trees.wilson_upper - trees.wilson_lower
    trees["bootstrap_width"] = trees.bootstrap_upper - trees.bootstrap_lower
    trees["width_ratio"] = trees.bootstrap_width / trees.wilson_width
    # Delta-method width for TPR = alpha * a / b with independent binomial a and b.
    a, b = trees.member_tied, trees.nonmember_tied
    rel_se = np.sqrt((1 - a) / (trees.n_members * a) + (1 - b) / (trees.n_nonmembers * b))
    trees["delta_width"] = np.where(trees.interpolation_regime, 2 * 1.959964 * trees.tpr * rel_se, np.nan)
    cols = ["dataset", "model", "target_fpr", "tpr", "interpolation_regime", "member_tied_count",
            "nonmember_tied_count", "tied_likelihood_ratio", "wilson_width", "bootstrap_width", "delta_width",
            "width_ratio"]
    trees[cols].to_csv(output_dir / "tie_block_tree_neg_loss.csv", index=False)
    with pd.option_context("display.width", 200, "display.max_columns", 20):
        print(trees[cols].round(4).to_string(index=False))
    return df


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Top-tie-block (interpolation regime) analysis of low-FPR operating points.")
    parser.add_argument("--project-root", type=Path, default=default_project_root())
    parser.add_argument("--attack-score-subdir", default="expanded_tabular_stage1/attack_scores")
    parser.add_argument(
        "--hardened-ci",
        type=Path,
        default=Path("analysis/results/final_ci_hardening/hardened_confidence_intervals.csv"),
    )
    parser.add_argument("--output-dir", type=Path, default=Path("analysis/results/tie_block_analysis"))
    return parser.parse_args()


def main() -> None:
    run_analysis(parse_args())


if __name__ == "__main__":
    main()
