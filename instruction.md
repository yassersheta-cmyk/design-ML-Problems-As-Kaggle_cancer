# Objective

Predict the binary `diagnosis` label for each row in `test.csv`.

- `1` = malignant
- `0` = benign

# Inputs

- `train.csv`: contains `id`, 30 numeric feature columns, and the target column `diagnosis`
- `test.csv`: contains `id` and the same 30 numeric feature columns, without the target column

# Output

Create a file named `submission.csv`.

# Submission Format

`submission.csv` must contain exactly these columns in this order:

1. `id`
2. `diagnosis`

Requirements:

- One row per row in `test.csv`
- `id` values must exactly match the ids in `test.csv`
- `diagnosis` must be a hard binary label: `0` or `1`

# Metric

The evaluation metric is classification accuracy.

The official scoring command is:

```bash
python3 score_submission.py --submission-path submission.csv --solution-path solution.csv
```

The scoring script prints a single numeric score.

# Constraints

- Do not use `id` as a predictive feature.
- Use only the columns provided in `train.csv`.
- Output hard labels only, not probabilities.
