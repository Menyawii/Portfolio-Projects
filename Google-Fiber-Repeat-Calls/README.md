# Google Fiber: Why Customers Call Back

A business intelligence project on repeat calls to a customer service team, built for the Google Business Intelligence Certificate. Three market-level call tables are combined in BigQuery into one dataset, that dataset drives a four-tab Tableau dashboard, and the findings below come from it.

**The question:** the service team wants fewer customers calling back and higher satisfaction, so it needs to know how often customers contact support repeatedly, and which markets and problem types drive those repeat calls.

The data is fictional and anonymised, supplied with the certificate case, covering 1 January to 31 March 2022.

## The data

One table, one row per **call date x market x problem type**: 1,350 rows over 90 days, 3 markets and 5 problem types, so every combination appears exactly once.

| Column | What it holds |
| --- | --- |
| `date_created` | date of the customer's first contact |
| `contacts_n` | how many customers had their first contact that day, in that market, with that problem type |
| `contacts_n_1` ... `contacts_n_7` | how many of those same customers called again 1 ... 7 days later |
| `new_market` | market_1, market_2, market_3: three anonymised city service areas |
| `new_type` | problem type: type_1 account management, type_2 technician troubleshooting, type_3 scheduling, type_4 construction, type_5 internet and wifi |

`contacts_n` is the size of the cohort, and each `contacts_n_k` counts the part of that same cohort that came back k days later. 182 rows (13.5%) have a null `contacts_n`; they are treated as zero in every total.

## The method

- [`sql/extraction_code.sql`](sql/extraction_code.sql) unions the three market tables with `UNION ALL` into one 11-column result. There is no filtering, cleaning or aggregating in the extraction, because the dashboard does the aggregating and keeping the raw grain lets every chart be re-cut.
- The result is exported to [`data/union_market.csv`](data/union_market.csv), the 1,350-row file in this folder. Every number in this README, the deck and the executive summary was calculated from that file.
- The workbook builds the dashboard: seven worksheets in four tabs (the data tables, next-day repeats, the day 1 to 7 cadence, and the Q1 comparison) plus a storyboard.
- The findings become the stakeholder deck.

## What the numbers show

- **Repeat calls are front-loaded.** Of 64,939 first contacts, 5,601 customers called again the next day and 1,978 called a week later, so 8.6 in every 100 first contacts became a next-day call and 3.0 in 100 became a call after seven days. Day 1 is 27.7% of all repeat contacts in the window, and the first two days 44.9%.
- **One market carries the repeat problem.** market_1 is 69.8% of first contacts, but market_3 has the highest repeat rate at 12.8 next-day repeats per 100 first contacts, against 7.5 in market_1 and 6.0 in market_2.
- **Internet and wifi is the repeat driver.** type_5 is 46.8% of first contacts and 59.1% of next-day repeats. Account management and scheduling are small in volume, 5.5% and 3.7%, but have the highest repeat propensity: 67.5% and 60.6% of those cohorts contacted support again within seven days, against 21.2% for technician troubleshooting.
- **Demand has a weekly shape.** Monday takes 17.3% of first contacts across the quarter, Sunday 8.3%.
- **Volume rises through the quarter.** March has 24,453 first contacts against 19,352 in February, a 26.4% rise.

## How I approached it

I unioned the three market tables rather than analysing them one at a time. They carry the same columns at the same grain, and the question is which markets drive repeats, so the comparison only exists once the markets sit in one dataset and one chart can hold all three.

I measured repeats as a rate per 100 first contacts rather than a raw count. Raw counts just track volume, and market_1 has 69.8% of the first contacts, so it would lead every count by construction. Per 100 first contacts market_3 leads instead, and that is the finding the service team can act on.

I ordered the four tabs so the dashboard reads from the data to the decision: the underlying tables first, so anyone can check a number against the grain, then the next-day repeats, then the day 1 to 7 cadence, then the quarter comparison by market and problem type.

I used bar charts for the month and weekday views. Both are discrete buckets with one value each, and a bar compares magnitudes directly, where a line would imply a continuity between Monday and Tuesday that does not exist.

The market-by-type view is the one that carries the recommendation, because it is the only place where volume and repeat propensity appear together: internet and wifi at 46.8% of first contacts and 59.1% of next-day repeats, in the market with the highest repeat rate.

I left out anything the data cannot support. The columns count contacts, not customers, so there is no unique repeat customer figure; a customer who calls on day 1 and again on day 3 appears in both columns. Nothing after day 7 is visible, so the repeat rate is a lower bound. And the dashboard shows where repeats concentrate, not why, so it makes no causal claim.

I checked the extraction before building anything on it: 1,350 rows, 90 distinct dates, 3 markets, 5 problem types, and 64,939 first contacts in total, which is the full 3 x 5 x 90 grid with nothing missing.

## Files

```
Google-Fiber-Repeat-Calls/
├── README.md                          this file
├── data/
│   └── union_market.csv               the analysis-ready dataset, 1,350 rows
├── docs/
│   ├── README.md                      index of the five documents
│   ├── Google-Fiber-Repeat-Calls-Presentation.pdf  the 16-slide deck
│   ├── executive-summary.pdf          the project in one document
│   ├── stakeholder-requirements.pdf   the five stakeholders and six requirements
│   ├── project-requirements.pdf       purpose, success criteria, roll-out
│   └── strategy-document.pdf          access, scope, and a spec for each chart
├── sql/
│   └── extraction_code.sql            the BigQuery query that builds the dataset
└── tableau/
    ├── README.md                      what the workbook contains and how to open it
    └── google-fiber-dashboard.twb     the workbook: seven worksheets, four tabs
```

## Notes

- The workbook opens in Tableau Desktop with its two connections pointed at [`data/union_market.csv`](data/union_market.csv). The packaged `.twbx` with the extracts embedded is delivered separately.
- The planning documents that set the scope before the build (stakeholder requirements, project requirements, strategy document) are in `docs/` beside the deck and the executive summary.
- Fictional, anonymised data supplied with the Google Business Intelligence Certificate case.
