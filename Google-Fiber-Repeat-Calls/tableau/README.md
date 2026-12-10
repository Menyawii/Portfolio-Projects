# tableau/

`google-fiber-dashboard.twb` is the Tableau workbook definition. It stores the build rather than the
data, so it opens in Tableau Desktop once its connection points at
[`../data/union_market.csv`](../data/union_market.csv); the packaged `.twbx` that carries the extract
is delivered separately.

The workbook holds four dashboards built from seven worksheets, plus a storyboard named `Repeat Calls`
that steps through all four. It has two connections, no calculated fields and no parameters.

| Tab | Worksheets | What it answers |
| --- | --- | --- |
| `Dashboard 1` | `Table`, `Table - Market and Type` | The detail behind every number: the eight contact-day columns per call date, and per market and problem type with market subtotals |
| `Dashboard 2` | `Day 1 - Graph - Market and Type`, `Repeats by Month` | Next-day repeats by market and type, and the day 0 to day 7 counts by month |
| `Dashboard 3` | `Repeats by Month`, `% Day 0 Repeats by Day of Week` | The day 0 to day 7 cadence across the quarter, and which weekday first contacts land on, as a share rather than a count |
| `Dashboard 4` | `% Day 0 by Market and Type`, `% Day 1 by Market and Type` | Which market and problem type take the largest share of first contacts, and of next-day repeats |

Storyboard `Repeat Calls`, in order: *Repeats by Month*, *Table*, *Day 1 Calls by Market*, *Day 0 and
Day 1 Calls*. Each point captures one of the four dashboards.

Both connections read the same eleven columns: `date_created`, the eight day counts `contacts_n` to
`contacts_n_7`, `new_market` and `new_type`, described in [`../data/`](../data/). **Data** is a union of
three per-market CSV exports, which is what `union_market.csv` holds, so the connection needs pointing at
that file. **Data 2** is a single-CSV export with its own captions (`Day 0` to `Day 7`, `Call Date`,
`Market`, `Call Type`) that no worksheet uses.

The percentage views are percent-of-total table calculations rather than calculated fields, so each
cell reads as a share of its pane. `Table`, `Table - Market and Type` and `Repeats by Month` each carry a
Measure Names filter that keeps only the eight contact-day measures.
