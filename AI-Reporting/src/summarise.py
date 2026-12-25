"""The two model steps: weekly commentary by region, and categories for the notes."""

import json
import re

import pandas as pd

import gemini

# What the issue notes get sorted into. Keep these words short: the hand check
# compares against them.
CATEGORIES = ["delivery", "pricing", "product_quality", "stock", "returns", "other"]

COMMENTARY_PROMPT = """You write two sentences of commentary for a weekly sales report.

Region: {region}
Week starting: {week_label}
This week: {orders} orders, {units} units, revenue ${revenue:,.2f}
Previous week revenue: {previous}
Change: {change}
Best category this week: {top_category}
Issue notes this week: {issues}

Say what moved and by how much, then the most likely reason from the issue notes if there is one.
No greeting, no heading, no advice. Two sentences only."""

NOTES_PROMPT = """Sort each customer issue note into exactly one category from this list: {categories}.

Return JSON in this shape and nothing else:
{{"items": [{{"id": "ORD-1001", "category": "delivery"}}]}}

Notes:
{notes}"""

# Fallback used when there is no key, so the pipeline still runs end to end.
KEYWORDS = {
    "delivery": ["late", "delay", "delivery", "courier", "shipped", "arrived", "address"],
    "pricing": ["price", "expensive", "discount", "quote", "cost"],
    "product_quality": ["damaged", "broken", "quality", "defective", "crushed", "scratch"],
    "stock": ["stock", "backorder", "unavailable", "held"],
    "returns": ["return", "refund", "exchange"],
}


def keyword_category(note):
    text = str(note).lower()
    for category, words in KEYWORDS.items():
        if any(word in text for word in words):
            return category
    return "other"


def tidy_category(value):
    value = str(value).strip().lower().replace("-", "_").replace(" ", "_")
    return value if value in CATEGORIES else "other"


def _items(answer):
    """Pull the list of {id, category} out of the model's JSON."""
    try:
        data = json.loads(answer)
    except json.JSONDecodeError:
        match = re.search(r"\{.*\}", answer, re.S)
        data = json.loads(match.group(0)) if match else {}
    if isinstance(data, list):
        return data
    items = data.get("items", [])
    return items if isinstance(items, list) else []


def categorise_notes(notes, offline=False, batch_size=40):
    """Add a category and its source to every note.

    Gemini does the sorting when a key is set. Without one the keyword fallback
    runs instead and says so in category_source.
    """
    out = notes.copy()
    if out.empty:
        out["category"] = []
        out["category_source"] = []
        return out

    if offline or not gemini.available():
        out["category"] = [keyword_category(note) for note in out["issue_note"]]
        out["category_source"] = "keyword_fallback"
        return out

    out["category"] = ""
    out["category_source"] = "gemini"

    # TODO: raise the batch size if you move off the free tier
    for start in range(0, len(out), batch_size):
        batch = out.iloc[start:start + batch_size]
        lines = "\n".join(f"{row.order_id}: {row.issue_note}" for row in batch.itertuples())
        answer = gemini.call(
            NOTES_PROMPT.format(categories=", ".join(CATEGORIES), notes=lines),
            json_mode=True,
        )
        found = {str(item.get("id", "")).strip(): tidy_category(item.get("category"))
                 for item in _items(answer)}
        for index in batch.index:
            order_id = str(out.at[index, "order_id"])
            if order_id in found:
                out.at[index, "category"] = found[order_id]
            else:
                out.at[index, "category"] = keyword_category(out.at[index, "issue_note"])
                out.at[index, "category_source"] = "keyword_fallback"

    return out


def commentary_for_region(region, week_label, orders, units, revenue, revenue_prev,
                          change_pct, top_category, issues, offline=False):
    """Two sentences comparing this week with the week before."""
    previous = "no earlier week in the export" if pd.isna(revenue_prev) else f"${revenue_prev:,.2f}"
    change = "not available" if pd.isna(change_pct) else f"{change_pct:+.1f}%"

    if offline or not gemini.available():
        return (f"[no API key] {region} took ${revenue:,.0f} in the week of {week_label}, "
                f"{change} on the week before.")

    prompt = COMMENTARY_PROMPT.format(
        region=region, week_label=week_label, orders=orders, units=units,
        revenue=revenue, previous=previous, change=change,
        top_category=top_category, issues=issues or "none recorded",
    )
    # TODO: tune the prompt once you have read a few weeks of output
    return gemini.call(prompt).strip()
