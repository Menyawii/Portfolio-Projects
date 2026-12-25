"""Run the pipeline: clean the export, validate it, summarise it, write the tables."""

import argparse
import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))

import clean as cleaning
import summarise

ROOT = Path(__file__).resolve().parent.parent


def weekly_table(df):
    """One row per region per week, with the week before next to it."""
    weekly = (
        df.groupby(["week_label", "region"])
        .agg(orders=("order_id", "nunique"), units=("units", "sum"), revenue=("revenue", "sum"))
        .reset_index()
        .sort_values(["region", "week_label"])
    )
    weekly["revenue"] = weekly["revenue"].round(2)
    weekly["revenue_prev_week"] = weekly.groupby("region")["revenue"].shift(1)
    weekly["revenue_change_pct"] = (
        (weekly["revenue"] / weekly["revenue_prev_week"] - 1) * 100
    ).round(1)

    top = (
        df.groupby(["week_label", "region", "category"])["revenue"]
        .sum()
        .reset_index()
        .sort_values("revenue", ascending=False)
        .drop_duplicates(["week_label", "region"])
        .rename(columns={"category": "top_category"})
    )
    weekly = weekly.merge(
        top[["week_label", "region", "top_category"]], on=["week_label", "region"], how="left"
    )
    return weekly


def issue_summary(notes):
    """(week, region) -> (count, 'delivery 4; pricing 2')."""
    summary = {}
    if notes.empty:
        return summary
    counts = notes.groupby(["week_label", "region", "category"]).size().reset_index(name="count")
    for (week, region), part in counts.groupby(["week_label", "region"]):
        part = part.sort_values("count", ascending=False)
        summary[(week, region)] = (
            int(part["count"].sum()),
            "; ".join(f"{row.category} {row.count}" for row in part.itertuples()),
        )
    return summary


def main():
    parser = argparse.ArgumentParser(description="Build the weekly reporting table.")
    parser.add_argument("--input", default=str(ROOT / "data" / "sales_export.csv"))
    parser.add_argument("--outdir", default=str(ROOT / "output"))
    parser.add_argument("--offline", action="store_true",
                        help="do not call the API even if a key is set")
    args = parser.parse_args()

    outdir = Path(args.outdir)
    outdir.mkdir(parents=True, exist_ok=True)

    raw = cleaning.load_raw(args.input)
    df = cleaning.clean(raw)
    print(f"export: {len(raw)} rows, kept {len(df)} after cleaning")

    checks = cleaning.validate(df, raw)
    checks.to_csv(outdir / "validation_report.csv", index=False)
    print(checks.to_string(index=False))

    reasons = cleaning.stop_reasons(df, raw)
    if reasons:
        for reason in reasons:
            print(f"stopped: {reason}")
        return 1

    notes = summarise.categorise_notes(
        df.loc[df["issue_note"] != "", ["order_id", "week_label", "region", "issue_note"]],
        offline=args.offline,
    )
    notes = notes.rename(columns={"issue_note": "note"})
    notes.to_csv(outdir / "note_categories.csv", index=False)
    print(f"notes: {len(notes)} categorised by {', '.join(notes['category_source'].unique())}")

    weekly = weekly_table(df)
    issues = issue_summary(notes)
    weekly["issue_count"] = [issues.get((row.week_label, row.region), (0, ""))[0]
                             for row in weekly.itertuples()]
    weekly["issue_categories"] = [issues.get((row.week_label, row.region), (0, ""))[1]
                                  for row in weekly.itertuples()]
    weekly["commentary"] = [
        summarise.commentary_for_region(
            region=row.region, week_label=row.week_label, orders=row.orders, units=row.units,
            revenue=row.revenue, revenue_prev=row.revenue_prev_week,
            change_pct=row.revenue_change_pct, top_category=row.top_category,
            issues=row.issue_categories, offline=args.offline,
        )
        for row in weekly.itertuples()
    ]

    # The sign-off columns start empty on purpose. A person fills them.
    weekly["reviewed"] = ""
    weekly["reviewer_note"] = ""

    columns = ["week_label", "region", "orders", "units", "revenue", "revenue_prev_week",
               "revenue_change_pct", "top_category", "issue_count", "issue_categories",
               "commentary", "reviewed", "reviewer_note"]
    weekly[columns].to_csv(outdir / "powerbi_weekly.csv", index=False)
    print(f"wrote {len(weekly)} rows to {outdir / 'powerbi_weekly.csv'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
