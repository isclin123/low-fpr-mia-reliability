# Audit Tool Examples

This directory contains small score-array examples for `analysis/run_audit_tool.py`.

The examples hold 1,000 members and 1,000 non-members sampled from Credit Default random-forest scores of an earlier development run. They are intended for CLI/API validation and documentation, not as paper evidence.

## Regenerate examples

`make_audit_tool_examples.py` samples from `analysis/results/core/`, which is not included in this repository. Pass `--source` to sample from another score file, for example `analysis/results/expanded_tabular_stage1/attack_scores/credit_default/random_forest/attack_scores.npz`.

Outputs:

- `analysis/examples/example_scores.npz`
- `analysis/examples/example_scores.csv`

## Run the NPZ example

```bash
python analysis/run_audit_tool.py \
  --input analysis/examples/example_scores.npz \
  --input-format npz \
  --output-dir analysis/results/audit_tool_example_npz \
  --dataset credit_default \
  --model random_forest \
  --n-bootstrap 25 \
  --n-repeats 10 \
  --sample-sizes 250 500 \
  --random-state 20260603
```

## Run the CSV example

```bash
python analysis/run_audit_tool.py \
  --input analysis/examples/example_scores.csv \
  --input-format csv \
  --output-dir analysis/results/audit_tool_example_csv \
  --score-names neg_loss confidence neg_entropy modified_entropy \
  --membership-column membership \
  --dataset credit_default \
  --model random_forest \
  --n-bootstrap 25 \
  --n-repeats 10 \
  --sample-sizes 250 500 \
  --random-state 20260603
```
