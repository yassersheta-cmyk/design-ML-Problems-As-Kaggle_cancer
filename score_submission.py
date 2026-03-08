import argparse
import csv
import sys

REQUIRED_COLUMNS = ["id", "diagnosis"]
VALID_LABELS = {"0", "1"}


def load_rows(path):
    with open(path, "r") as handle:
        reader = csv.DictReader(handle)
        if reader.fieldnames is None:
            raise ValueError("CSV file is missing a header row")
        missing = [col for col in REQUIRED_COLUMNS if col not in reader.fieldnames]
        if missing:
            raise ValueError("CSV file is missing required columns: {}".format(", ".join(missing)))
        return list(reader)


def validate_submission(submission_rows, solution_rows):
    if len(submission_rows) != len(solution_rows):
        raise ValueError("Row count mismatch: submission has {}, expected {}".format(len(submission_rows), len(solution_rows)))
    submission_ids = [row["id"] for row in submission_rows]
    solution_ids = [row["id"] for row in solution_rows]
    if submission_ids != solution_ids:
        raise ValueError("Submission ids must exactly match solution ids and order")
    for row in submission_rows:
        if str(row["diagnosis"]).strip() not in VALID_LABELS:
            raise ValueError("diagnosis must be binary 0/1 for every row")


def accuracy_score(submission_rows, solution_rows):
    correct = 0
    total = len(solution_rows)
    for pred_row, sol_row in zip(submission_rows, solution_rows):
        if str(pred_row["diagnosis"]).strip() == str(sol_row["diagnosis"]).strip():
            correct += 1
    return float(correct) / float(total)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--submission-path", required=True)
    parser.add_argument("--solution-path", required=True)
    args = parser.parse_args()
    submission_rows = load_rows(args.submission_path)
    solution_rows = load_rows(args.solution_path)
    validate_submission(submission_rows, solution_rows)
    score = accuracy_score(submission_rows, solution_rows)
    sys.stdout.write("{:.10f}\n".format(score))


if __name__ == "__main__":
    main()
