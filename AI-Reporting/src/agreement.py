"""Turn the hand-check sheet into an agreement percentage."""

import argparse
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent


def normalise(value):
    return str(value).strip().lower().replace("-", "_").replace(" ", "_")


def main():
    parser = argparse.ArgumentParser(description="Agreement between the model and my answers.")
    parser.add_argument("--sheet", default=str(ROOT / "handcheck" / "worksheet.csv"))
    args = parser.parse_args()

    sheet = pd.read_csv(args.sheet, dtype=str, keep_default_na=False)
    answered = sheet["your_category"].str.strip() != ""

    sheet.loc[answered, "match"] = [
        "1" if normalise(mine) == normalise(model) else "0"
        for mine, model in zip(sheet.loc[answered, "your_category"],
                               sheet.loc[answered, "model_category"])
    ]

    checked = int(answered.sum())
    matched = int((sheet["match"] == "1").sum())
    agreement = matched / checked * 100 if checked else 0.0

    print(f"checked {checked} of {len(sheet)} records")
    print(f"agreement: {matched}/{checked} = {agreement:.1f}%")

    misses = sheet[sheet["match"] == "0"][["record_id", "note", "model_category", "your_category"]]
    if not misses.empty:
        print("\nwhere the model and I disagreed:")
        print(misses.to_string(index=False))

    sheet.to_csv(args.sheet, index=False)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
