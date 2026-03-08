# Data Sanity Checks

Start by confirming that `train.csv` contains one `id` column, one binary target column `diagnosis`, and the expected numeric measurement features. Check for parsing issues, duplicate ids, and any accidental missing values before modeling. Because SVC is sensitive to feature scale and margin geometry, unstable or malformed numeric inputs can noticeably affect performance.

# Validation Strategy

This task was packaged with a deterministic random 80/20 split using seed 42, but during development I would still evaluate candidate models with cross-validation inside the training data. Since the notebook workflow is centered on SVC, I would compare settings using validation accuracy and keep the final selection process simple to avoid overfitting a small dataset.

# Preprocessing Plan

The notebook workflow drops `id`, encodes `diagnosis` as 0/1, and relies on a feature-filtering step based on target correlation. I would reproduce that logic carefully using training data only: compute the correlation screen on the training split, keep informative features, then standardize the selected numeric columns before fitting SVC. Scaling is essential here because SVC is highly sensitive to differences in feature magnitude.

# Baseline Model

My baseline would be `SVC()` on the scaled training data. This mirrors the notebook directly and provides a clean benchmark for binary classification on structured numeric measurements. After that baseline, I would tune a small set of hyperparameters rather than switching model families immediately.

# Iteration Plan

The notebook also explores `GridSearchCV`, so my main refinement path would be:

1. start with default `SVC()`
2. tune `kernel`, `C`, and `gamma` with cross-validation
3. compare the default model to the best grid-searched SVC
4. keep the final pipeline simple and reproducible

In the reference notebook, the strongest configuration found was an RBF kernel with `C=10` and `gamma=0.01`, so that is a strong candidate final model.

# Error Analysis

I would inspect false positives and false negatives separately, especially cases near the decision boundary. Because the data contains many related morphology features, borderline tumors may have overlapping values even after feature filtering. If performance is unstable, I would check whether the selected feature subset changes too much across folds.

# Leaderboard Safety

This is a relatively small tabular dataset, so repeated tuning against one split can overfit quickly. I would prefer a modest hyperparameter search and stable cross-validation behavior over aggressive optimization. Any feature filtering or scaling decision should be learned only from training data to avoid leakage.

# Submission Checks

Before exporting `submission.csv`, verify that:

1. the file contains exactly `id,diagnosis`
2. every `id` matches `test.csv`
3. every prediction is a hard binary label `0` or `1`
4. `score_submission.py` runs successfully on the exported file
