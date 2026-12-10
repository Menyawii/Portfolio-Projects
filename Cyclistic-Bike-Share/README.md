# Cyclistic Bike-Share: Station Demand Dashboard

A Tableau dashboard and a BigQuery pipeline that answer one question for a bike-share operator: **where should Cyclistic put its next stations in New York City?**

Cyclistic is a fictional operator. In the case, a shared-bike company partners with New York City, riders pick a bike up at one station and leave it at another, and the Customer Growth Team needs evidence on where and when that demand happens before it commits next year's station plan. The stakeholder brief puts the question as "how can we apply customer usage insights to inform new station growth?"

Built for the Google Business Intelligence Certificate.

## The data

Four sources, all joined inside one BigQuery query:

| Source | What it supplies |
| --- | --- |
| NYC Citi Bike trips (public `citibike_trips`, 2014-2015) | one row per ride: rider type, start and end station, timestamps, duration |
| Census zip code boundaries (`geo_us_boundaries.zip_codes`) | the zip code each station's coordinates fall inside |
| NOAA daily weather (`noaa_gsod`), Central Park station 94728 | that day's temperature, wind speed and precipitation |
| A zip lookup table | zip code to borough and neighborhood |

Trip dates are shifted forward five years in the query, so the analysis reads as 2019-2020 without changing the shape of the week or the season.

## The method

The query turns raw rides into the small table Tableau can draw fast. It joins each trip's start and end coordinates to a zip code, a borough and a neighborhood, attaches the weather for the day the trip started, rounds duration into ten-minute buckets, and groups everything down to one row per user type, start location, end location, day, weather and duration bucket, with a count of trips.

That aggregated table is the only input the workbook needs. The workbook holds three dashboards built from nine worksheets:

| Tab | What it answers |
| --- | --- |
| Seasonality | when demand happens: monthly trip totals by rider type, and a neighborhood by month grid |
| Summer Trends | where demand sits: borough and neighborhood maps, plus trips and average duration by neighborhood |
| Top Trips | how far riders go: total trip minutes by start location and by destination |

Four calculated fields (`Number of Trips`, `Start Months`, `Month`, `Metrics Selector`) and two parameters (Metrics, Demographic) drive the views.

## What the numbers show

Over the 155 days the target table covers (1 January to 4 June 2019, 418,798 rides):

- **Subscribers do almost all the riding.** 383,322 rides (91.5%) against 35,476 for casual customers (8.5%).
- **Customers ride about twice as long.** 27.0 minutes on average against 13.2 for subscribers, which makes casual riders 15.9% of all ride minutes from 8.5% of the rides.
- **Demand is seasonal.** Rides climb from 48,862 in January to 140,171 in May, close to four times February's 35,475, and the customer share of rides rises from 2.6% to 12.3%.
- **Demand is concentrated.** 93.3% of rides start in Manhattan, and four neighborhoods account for 83.1% of all rides: Chelsea and Clinton (126,138 rides, 30.1%), the Lower East Side (90,319, 21.6%), Gramercy Park and Murray Hill, and Greenwich Village and Soho.
- **The same two neighborhoods lead trip minutes** for both start and end location, so the busiest places to pick up a bike are also where the bikes are tied up longest.

## How I approached it

I built the target table at the grain the dashboards draw from: one row per rider type, start location, end location, day, weather and duration bucket. Trip-level rows would have meant shipping millions of individual rides into Tableau, and anything coarser would have made the neighborhood and seasonality views impossible.

I joined the trips to the zip boundaries rather than treating geography as a separate analysis. A station only becomes a place once it has a zip, and a zip only becomes a neighborhood through the lookup table, so the joins are what turn coordinates into the rows the maps draw.

I joined the weather to the trips rather than reporting it beside them. The question is whether rain or heat changes how people ride, and that only exists as a property of a particular day's trips.

I split subscribers and customers on every view. The two behave differently enough that a combined total hides what the growth team is looking for: casual riders are a small share of rides but ride about twice as long, so they matter far more in minutes than in trips.

I used a stacked bar for the monthly series rather than a line. The two rider types add up to the month's total, and a stack shows the total and the mix in the same bar; a line would imply a smooth trend between months that the data does not support.

I ranked the top-trips view by trip minutes rather than trip counts. Ranking by count only returns the busiest commuter stations, which the business already knows about; ranking by minutes shows where bikes are tied up, which is the thing a station plan has to pay for.

I checked the headline numbers against the workbook's own extract instead of reading tiles by eye, so the deck and the dashboard cannot disagree.

I left out anything the source cannot support. There is no cost, capacity or revenue field in the trips data, so the dashboard answers where and when demand happens, and stops there.

## Files

```
Cyclistic-Bike-Share/
├── README.md                        this file
├── data/
│   ├── README.md                    what the sample is and what each column holds
│   └── target_table_sample.csv      a 1,669-row sample of the query's output
├── docs/
│   ├── README.md                    index of the five documents
│   ├── cyclistic-presentation.pdf   the 20-slide deck
│   ├── executive-summary.pdf        the project in two pages
│   ├── stakeholder-requirements.pdf the client brief
│   ├── project-requirements.pdf     scope, dependencies, success criteria
│   └── strategy-document.pdf        the dashboard spec
├── sql/
│   ├── README.md                    what the query does
│   └── extraction_code.sql          the BigQuery query that builds the dataset
├── tableau/
│   ├── README.md                    the workbook's tabs, worksheets and calculated fields
│   └── Cyclistic-Dashboard.twb      the Tableau workbook definition
```

## Notes

- The full dataset the query produces is 58,406 rows and about 7 MB, so this folder carries a sample of it. Running [`sql/extraction_code.sql`](sql/extraction_code.sql) rebuilds the rest.
- The workbook definition is in [`tableau/Cyclistic-Dashboard.twb`](tableau/Cyclistic-Dashboard.twb). It holds the build and not the data, so it needs its two extracts to render in Tableau Desktop; the packaged `.twbx` that embeds them is too large to store here. The tabs, worksheets and calculated fields are described in [`tableau/README.md`](tableau/README.md).
- Cyclistic is a fictional operator; the Citi Bike trips are public data. The business scenario comes from the Google Business Intelligence Certificate.
