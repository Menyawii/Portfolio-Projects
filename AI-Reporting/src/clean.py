"""Load, clean and validate the raw sales export."""

import pandas as pd

REQUIRED_COLUMNS = [
    "order_id",
    "order_date",
    "region",
    "sales_rep",
    "category",
    "units",
    "unit_price",
    "issue_note",
]

# The regions the export is allowed to contain.
REGIONS = ["North", "South", "East", "West"]

TEXT_COLUMNS = ["region", "sales_rep", "category", "issue_note"]


def load_raw(path):
    """Read everything as text so nothing is guessed before cleaning."""
    raw = pd.read_csv(path, dtype=str, keep_default_na=False)
    missing = [column for column in REQUIRED_COLUMNS if column not in raw.columns]
    if missing:
        raise ValueError(f"the export is missing columns: {missing}")
    return raw


def parse_dates(values):
    """Two formats turn up in the export: 2026-11-03 and 03/11/2026."""
    iso = pd.to_datetime(values, format="%Y-%m-%d", errors="coerce")
    day_first = pd.to_datetime(values, format="%d/%m/%Y", errors="coerce")
    return iso.fillna(day_first)


def parse_number(values):
    """'$1,250.00' -> 1250.0 and ' 3 ' -> 3.0."""
    stripped = values.astype(str).str.replace(r"[^0-9.\-]", "", regex=True)
    return pd.to_numeric(stripped, errors="coerce")


def clean(raw):
    """Fix the known problems in the export and add the derived columns."""
    df = raw.copy()

    for column in TEXT_COLUMNS:
        df[column] = df[column].astype(str).str.strip()

    df["order_date"] = parse_dates(df["order_date"])
    df["units"] = parse_number(df["units"])
    df["unit_price"] = parse_number(df["unit_price"])

    # A row with no date, no region or no numbers cannot be reported on.
    df = df.dropna(subset=["order_date", "units", "unit_price"])
    df = df[df["region"] != ""]

    # The export repeats orders that were edited: keep the first copy.
    df = df.drop_duplicates(subset="order_id", keep="first")

    df["revenue"] = (df["units"] * df["unit_price"]).round(2)

    # Week starting Monday, as a label Power BI can sort on.
    df["week_start"] = df["order_date"] - pd.to_timedelta(df["order_date"].dt.weekday, unit="D")
    df["week_label"] = df["week_start"].dt.strftime("%Y-%m-%d")

    # TODO: the rules that are specific to your data, for example
    #   - negative units are returns: keep them in revenue, or take them out and report separately?
    #   - fold category spellings into one list per category
    #   - when unit_price is missing but the order total is known, back the price out

    return df.reset_index(drop=True)


def validate(df, raw):
    """The checks worth looking at before the numbers go anywhere."""
    rows = []

    def add(check, found, status):
        rows.append({"check": check, "found": found, "status": status})

    duplicates = int(raw["order_id"].duplicated().sum())
    add("duplicate order ids in the export", duplicates, "ok" if duplicates == 0 else "fixed")

    dropped = len(raw) - len(df)
    add("rows dropped in cleaning", dropped, "ok" if dropped == 0 else "fixed")

    negatives = int((df["units"] <= 0).sum())
    add("orders with zero or negative units", negatives, "ok" if negatives == 0 else "check")

    unknown = sorted(set(df["region"]) - set(REGIONS))
    add("regions outside the list", ", ".join(unknown) if unknown else "none",
        "ok" if not unknown else "check")

    add("orders with no issue note", int((df["issue_note"] == "").sum()), "ok")
    add("weeks covered", int(df["week_label"].nunique()), "ok")

    # TODO: the checks that matter for your data, for example
    #   - a unit price above the price list for that category
    #   - a week with far fewer orders than the others
    #   - a sales rep who is not on the roster

    return pd.DataFrame(rows)


def stop_reasons(df, raw):
    """Reasons to stop the run instead of publishing a table."""
    reasons = []
    if df.empty:
        return ["no rows left after cleaning"]

    dropped = 1 - len(df) / max(len(raw), 1)
    if dropped > 0.10:
        reasons.append(f"{dropped:.0%} of the export dropped in cleaning, over the 10% limit")

    # TODO: your own stop rules
    return reasons
