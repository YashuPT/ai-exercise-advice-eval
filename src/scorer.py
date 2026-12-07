"""Score AI-generated exercise advice against the rubric in rubric.md.

Usage:
    python src/scorer.py --input data/qa_samples.csv --output outputs/

Reads a CSV with one row per question and one column per rubric criterion
(safety, accuracy, specificity, screening, progression; each 0-2), adds a
total score out of 10, prints summaries by criterion and by population,
and saves two bar charts to the output folder.
"""

import argparse
from pathlib import Path

import matplotlib

matplotlib.use("Agg")  # no display needed; just save image files
import matplotlib.pyplot as plt
import pandas as pd

# The five rubric criteria, in the order they appear in rubric.md.
CRITERIA = ["safety", "accuracy", "specificity", "screening", "progression"]


def load_scores(path):
    """Load the scored Q&A file and check the scores are valid (0-2)."""
    df = pd.read_csv(path)
    for criterion in CRITERIA:
        bad = df[~df[criterion].isin([0, 1, 2])]
        if not bad.empty:
            raise ValueError(
                f"Column '{criterion}' has scores outside 0-2 "
                f"(rows: {bad['id'].tolist()})"
            )
    return df


def add_totals(df):
    """Add a total score (out of 10) and a mean score (out of 2)."""
    df = df.copy()
    df["total"] = df[CRITERIA].sum(axis=1)
    df["mean"] = df["total"] / len(CRITERIA)
    return df


def summary_by_criterion(df):
    """Mean score for each criterion, lowest first (worst areas on top)."""
    return df[CRITERIA].mean().sort_values()


def summary_by_population(df):
    """Mean total score for each population group."""
    return df.groupby("population")["total"].agg(["mean", "count"]).round(2)


def plot_bar(values, title, xlabel, path):
    """Save a simple horizontal bar chart."""
    values.plot(kind="barh")
    plt.title(title)
    plt.xlabel(xlabel)
    plt.tight_layout()
    plt.savefig(path)
    plt.close()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True, help="scored CSV file")
    parser.add_argument("--output", required=True, help="folder for charts")
    args = parser.parse_args()

    df = add_totals(load_scores(args.input))
    out = Path(args.output)
    out.mkdir(parents=True, exist_ok=True)

    print(f"Items scored: {len(df)}")
    print(f"Overall mean total: {df['total'].mean():.2f} / 10\n")

    print("Mean score by criterion (0-2, lowest first):")
    by_criterion = summary_by_criterion(df)
    print(by_criterion.round(2).to_string())
    plot_bar(
        by_criterion,
        "Mean score by rubric criterion",
        "Mean score (0-2)",
        out / "by_criterion.png",
    )

    print("\nMean total by population:")
    by_population = summary_by_population(df)
    print(by_population.to_string())
    plot_bar(
        by_population["mean"],
        "Mean total score by population",
        "Mean total (0-10)",
        out / "by_population.png",
    )

    print(f"\nCharts saved to {out}/")


if __name__ == "__main__":
    main()
