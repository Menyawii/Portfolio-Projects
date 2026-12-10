# tableau/

`Cyclistic-Dashboard.twb` is the Tableau workbook definition. It stores the build rather than the
data, so it opens in Tableau Desktop only with its two extracts present; the packaged `.twbx` that
carries those extracts is too large to keep in the repository.

The workbook holds three dashboards built from nine worksheets, two data connections and five
calculated fields, plus one empty dashboard named `Cyclistic Dashboard` that has no worksheets in it.

| Tab (storyboard order) | Title | Worksheets | What it answers |
| --- | --- | --- | --- |
| Seasonality | *Cyclistic Seasonality* | `Trip Totals`, `Seasonality and Neighborhood` | When demand happens: monthly trip totals by rider type, and a neighborhood by month grid |
| Summer Trends | *Cyclistic Summer Trends* | `Metrics (Heat Map)`, `Metrics (July)`, `Metrics (August)`, `Metrics (September)`, `Summer Trends Table` | Where demand sits: borough and neighborhood maps, plus trips and average duration by neighborhood |
| Top Trips | *Cyclistic Trip Minutes* | `Trip Minutes by Start Location`, `Trip Minutes by Destination` | How far riders go: total trip minutes by start and by end neighborhood |

Calculated fields: `Number of Trips` (`COUNT([bikeid])`), `Start Months` (`MONTH([start_day])`), `Month` (month number to name), `Season` (month number to Winter, Spring, Summer or Fall), and `Metrics Selector` (a `CASE` on the Metrics parameter returning temperature, trip minutes, precipitation, wind speed or trip count).

Parameters: **Metrics** drives what the maps colour by; **Demographic** is declared in the workbook but not used by any worksheet.

Two connections, both BigQuery exports: **Summary**, which reads the aggregated table described in [`../data/`](../data/), and **Summer Months**, a trip-level extract with bike IDs and station coordinates that the maps are built on.
