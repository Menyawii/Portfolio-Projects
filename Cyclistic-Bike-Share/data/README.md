# data/

`target_table_sample.csv` is a sample of the query's output: every 35th row of the full export, so it
covers the whole period (1 January to 4 June 2019) rather than only the start of it. 1,669 rows and
the same 14 columns, with the header and every value exactly as the query produced them. It is a
sample, not a summary: totals computed from it will not match the full set.

The full export is 58,406 rows and 418,798 rides. It is too large to store here; run
[`../sql/extraction_code.sql`](../sql/extraction_code.sql) to rebuild it.

Each row is one combination of user type, start location, end location, day and duration bucket, with
the number of rides that fall into it:

| Column | What it holds |
| --- | --- |
| `usertype` | Subscriber or Customer |
| `zip_code_start`, `borough_start`, `neighborhood_start` | where the ride began |
| `zip_code_end`, `borough_end`, `neighborhood_end` | where it ended |
| `start_day`, `stop_day` | the trip dates, shifted five years to read as 2019-2020 |
| `day_mean_temperature`, `day_mean_wind_speed`, `day_total_precipitation` | that day's Central Park weather, in NOAA's units: Fahrenheit, knots, inches |
| `trip_minutes` | trip duration rounded to the nearest 10 minutes |
| `trip_count` | how many rides fall into that row |

The headline figures are in the main [README](../README.md#what-the-numbers-show).
