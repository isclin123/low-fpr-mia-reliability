"""Emit the LaTeX body rows of manuscript v2 Table 5 (top tie block at 0.1% FPR).

Reads the outputs of `tie_block_analysis.py`.

Usage, from the repository root:
    python analysis/make_table5.py
"""

from __future__ import annotations

import argparse
import math
from pathlib import Path

import pandas as pd


DATASET_LABELS = {
    "credit_default": "Credit Default",
    "covertype": "Covertype",
    "adult_income": "Adult Income",
    "bank_marketing": "Bank Marketing",
    "diabetes_readmission": "Diabetes Readmission",
}
MODEL_LABELS = {"random_forest": "RF", "extra_trees": "ET"}


def sig2(x: float) -> str:
    """Plain-decimal string with two significant digits."""
    if x == 0:
        return "0"
    s = f"{x:#.2g}"
    if "e" in s:
        s = f"{x:.{1 - math.floor(math.log10(abs(x)))}f}"
    return s


def ratio3(x: float) -> str:
    """Three significant digits without a trailing decimal point."""
    return f"{x:#.3g}".rstrip(".")


def table_rows(results_dir: Path) -> list[str]:
    trees = pd.read_csv(results_dir / "tie_block_tree_neg_loss.csv")
    full = pd.read_csv(results_dir / "tie_block_all_rows.csv")
    tied = full[(full.attack_score == "neg_loss") & (full.target_fpr == 0.001)][
        ["dataset", "model", "member_tied", "nonmember_tied"]
    ]
    t = trees[trees.target_fpr == 0.001].merge(tied, on=["dataset", "model"])
    order = [(d, m) for d in DATASET_LABELS for m in MODEL_LABELS]
    t = t.set_index(["dataset", "model"]).loc[order].reset_index()
    return [
        f"{DATASET_LABELS[r.dataset]} & {MODEL_LABELS[r.model]} & {int(r.member_tied_count):,} & "
        f"{int(r.nonmember_tied_count):,} & {ratio3(r.tied_likelihood_ratio)} & "
        f"({r.member_tied:.4f}, {r.nonmember_tied:.4f}) & {r.tpr:.4f} & "
        f"{sig2(r.bootstrap_width)} & {sig2(r.delta_width)} & {sig2(r.wilson_width)} \\\\"
        for _, r in t.iterrows()
    ]


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Print the LaTeX rows of manuscript v2 Table 5.")
    parser.add_argument("--results-dir", type=Path, default=Path("analysis/results/tie_block_analysis"))
    return parser.parse_args()


def main() -> None:
    print("\n".join(table_rows(parse_args().results_dir)))


if __name__ == "__main__":
    main()
