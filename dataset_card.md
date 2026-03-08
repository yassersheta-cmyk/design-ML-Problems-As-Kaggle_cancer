## Overview

This dataset is a binary breast cancer diagnosis task derived from digitized fine needle aspirate measurements of breast mass cell nuclei. Each row represents one case, with numeric morphology features summarizing size, texture, perimeter, area, smoothness, compactness, concavity, symmetry, and related standard error and worst-value measurements. The task objective is to predict the binary `diagnosis` label from these structured measurements.

## Source

The dataset is adapted from the Breast Cancer Wisconsin (Diagnostic) dataset from the UCI Machine Learning Repository:

- https://archive.ics.uci.edu/dataset/17/breast+cancer+wisconsin+diagnostic

The binary label in this task is encoded as `1` for malignant and `0` for benign.

## License

CC-BY-4.0

Source reference:

- https://archive.ics.uci.edu/dataset/17/breast+cancer+wisconsin+diagnostic

## Features

The feature set contains 30 numeric columns grouped into three families:

- `*_mean`: average nucleus measurements
- `*_se`: standard error measurements
- `*_worst`: extreme or largest observed measurements

The measurements cover radius, texture, perimeter, area, smoothness, compactness, concavity, concave points, symmetry, and fractal dimension. The `id` column is a record identifier for each instance. 

## Splitting & Leakage


Random stratified split with a fixed seed. The target column `diagnosis` was removed from `test.csv` and kept only in `solution.csv`.

The `id` column is an identifier only and should not be used as a feature.

No known temporal, post-outcome, treatment, or follow-up columns are present. Highly correlated features exist, but that is not data leakage.

In summary: Random stratified split, no known leakage risks beyond the identifier column.


