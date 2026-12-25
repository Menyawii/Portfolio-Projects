"""Write a small sample export so the pipeline runs without the real data."""

import csv
import random
from datetime import date, timedelta
from pathlib import Path

random.seed(7)

OUT = Path(__file__).resolve().parent / "sales_export.csv"

REGIONS = ["North", "South", "East", "West"]
REPS = {
    "North": ["Hana Adel", "Omar Fathy"],
    "South": ["Mona Saleh", "Omar Fathy"],
    "East": ["Karim Nabil"],
    "West": ["Hana Adel", "Karim Nabil"],
}
# category: (low price, high price, weight, fewest units, most units)
CATEGORIES = {
    "Power Tools": (150, 320, 35, 1, 2),
    "Hand Tools": (25, 70, 25, 2, 4),
    "Safety": (30, 90, 15, 2, 3),
    "Garden": (40, 130, 15, 1, 3),
    "Accessories": (10, 35, 10, 3, 5),
}
NOTES = [
    "delivery arrived two days late",
    "customer asked for a discount on the next order",
    "unit arrived damaged, replacement sent",
    "item out of stock, order held for a week",
    "customer returned the item, wrong size",
    "price higher than the quote they had",
    "courier left the box at the wrong address",
    "box was crushed but the tool is fine",
    "asked to exchange for a different model",
    "backorder pushed the delivery into next month",
    "client says the price went up since last quarter",
    "quality is fine, they want a bigger order",
    "",
    "",
    "",
]

FIELDS = ["order_id", "order_date", "region", "sales_rep", "category", "units", "unit_price", "issue_note"]


def build_rows():
    rows = []
    order = 1000
    start = date(2026, 11, 2)
    names = list(CATEGORIES)
    weights = [CATEGORIES[c][2] for c in names]

    for week in range(6):
        week_start = start + timedelta(weeks=week)
        for region in REGIONS:
            # each region leans on one category that week, so the top category moves
            focus = random.choice(names)
            week_weights = [weight * 3 if name == focus else weight
                            for name, weight in zip(names, weights)]
            for _ in range(random.randint(30, 45)):
                category = random.choices(names, weights=week_weights)[0]
                low, high, _, fewest, most = CATEGORIES[category]
                price = round(random.uniform(low, high), 2)
                units = random.randint(fewest, most)
                day = week_start + timedelta(days=random.randint(0, 6))
                rows.append({
                    "order_id": f"ORD-{order}",
                    "order_date": day.isoformat(),
                    "region": region,
                    "sales_rep": random.choice(REPS[region]),
                    "category": category,
                    "units": str(units),
                    "unit_price": f"{price:.2f}",
                    "issue_note": random.choice(NOTES),
                })
                order += 1
    return rows


def add_the_mess(rows):
    """The problems the cleaning step is expected to handle."""
    for row in rows:
        # prices sometimes carry a currency symbol and thousands separators
        if random.random() < 0.4:
            row["unit_price"] = f"${float(row['unit_price']):,.2f}"
        # dates are written both ways
        if random.random() < 0.25:
            year, month, day = row["order_date"].split("-")
            row["order_date"] = f"{day}/{month}/{year}"
        # a few units are padded with spaces
        if random.random() < 0.1:
            row["units"] = f" {row['units']} "
        # returns show up as negative units
        if random.random() < 0.03:
            row["units"] = "-1"
        # region names pick up stray spaces
        if random.random() < 0.03:
            row["region"] = f" {row['region']}"

    # some rows lost their region entirely
    for row in random.sample(rows, 5):
        row["region"] = ""

    # the export repeats orders that were edited
    rows.extend(dict(row) for row in random.sample(rows, 6))
    random.shuffle(rows)
    return rows


def main():
    rows = add_the_mess(build_rows())
    with OUT.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)
    print(f"wrote {len(rows)} rows to {OUT}")


if __name__ == "__main__":
    main()
