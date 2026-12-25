"""Build the hand-check sheet from the pipeline output."""

import argparse
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent


def main():
    parser = argparse.ArgumentParser(description="Write the 50-record hand-check sheet.")
    parser.add_argument("--notes", default=str(ROOT / "output" / "note_categories.csv"))
    parser.add_argument("--out", default=str(ROOT / "handcheck" / "worksheet.csv"))
    parser.add_argument("--rows", type=int, default=50)
    args = parser.parse_args()

    notes = pd.read_csv(args.notes)
    if len(notes) < args.rows:
        print(f"only {len(notes)} notes in the output, using all of them")
    sample = notes.sample(n=min(args.rows, len(notes)), random_state=7).sort_values("week_label")

    sheet = pd.DataFrame({
        "record_id": sample["order_id"].values,
        "week_label": sample["week_label"].values,
        "region": sample["region"].values,
        "note": sample["note"].values,
        "model_category": sample["category"].values,
        "your_category": "",
        "match": "",
    })

    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    sheet.to_csv(out, index=False)
    print(f"wrote {len(sheet)} records to {out}")


if __name__ == "__main__":
    main()
