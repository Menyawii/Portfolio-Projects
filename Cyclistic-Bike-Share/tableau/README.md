# tableau/

The dashboard was built in Tableau Desktop. The workbook definition itself is not stored in this folder: the `.twb` holds the build but not the data, so it only opens with its two extracts present, and the packaged `.twbx` that carries those extracts is too large to keep in the repository.

What is here is the workbook's structure, so the build can be read without opening it: three dashboards, ten worksheets, two data connections and four calculated fields.

| Tab (storyboard order) | Title | Worksheets | What it answers |
| --- | --- | --- | --- |
| Seasonality | *Cyclistic Seasonality* | `Trip Totals`, `Seasonality and Neighborhood` | When demand happens: monthly trip totals by rider type, and a neighborhood by month grid |
| Summer Trends | *Cyclistic Summer Trends* | `Metrics (Heat Map)`, `Metrics (July)`, `Metrics (August)`, `Metrics (September)`, `Summer Trends Table` | Where demand sits: borough and neighborhood maps, plus trips and average duration by neighborhood |
| Top Trips | *Cyclistic Trip Minutes* | `Trip Minutes by Start Location`, `Trip Minutes by Destination` | How far riders go: total trip minutes by start and by end neighborhood |

Calculated fields: `Number of Trips` (`COUNT([bikeid])`), `Start Months` (`MONTH([start_day])`), `Month` (month number to name), and `Metrics Selector` (a `CASE` on the Metrics parameter returning temperature, trip minutes, precipitation, wind speed or trip count).

Parameters: **Metrics** drives what the maps colour by; **Demographic** is declared in the workbook but not used by any worksheet.

Two connections, both BigQuery exports: **Summary**, which reads the aggregated table described in [`../data/`](../data/), and **Summer Months**, a trip-level extract with bike IDs and station coordinates that the maps are built on.
