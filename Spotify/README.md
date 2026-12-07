# Spotify Streaming Analysis

Three exports of the public Spotify charts, turned into two dashboards and a presentation: an Excel workbook for the pivot work, a Power BI report for the interactive view, and a deck that walks through how the data was collected and what the team read in it. The question behind it was simple. Everyone knows what is at the top of the chart today, but which songs and artists actually hold the most streams over years, and how much of that comes from being featured on someone else's record.

**Live dashboard:** https://app.powerbi.com/view?r=eyJrIjoiOGMxYmU1ZDItZDNiMC00MzRlLWJmMzctNjIyOGJlMjE5MzA4IiwidCI6ImVhZjYyNGM4LWEwYzQtNDE5NS04N2QyLTQ0M2U1ZDc1MTZjZCIsImMiOjh9

## What is in the folder

| File | What it is | Open it with |
| --- | --- | --- |
| `Spotidash.pbix` | The Power BI report. One page, seven visuals and two slicers, one for artist and one for song. The published version is linked above and opens without Power BI installed. | Power BI Desktop |
| `exceldash.xlsm` | The Excel workbook. The three data sheets plus a pivot dashboard on `Sheet4`. | Excel |
| `Spotify-Charts-Analysis.pptx` | The presentation: how the data was collected, the three source tables, and the insights. | PowerPoint, Slides or Keynote |
| `global_data.csv` | 7,138 songs: weeks on chart, weeks in the top 10, peak position, weeks at number 1, peak streams, total streams. | Excel, Power BI, or any CSV reader |
| `artists_data1.csv` | 2,998 artists: total streams, daily streams, and the split between streams as the lead artist, solo, and as a feature. | same |
| `listeners_data.csv` | 2,500 artists: monthly listeners, the day's change, peak rank, peak listeners. | same |

The report and the workbook both read the CSVs, so keep the file names as they are if you re-open either one.

## What the numbers show

**The catalogue is top heavy.** The 7,138 songs in the song table carry 901 billion streams between them, and the top 100 songs hold 19.8% of that. The median song sits on the chart for 4 weeks and takes 26 million streams, which is the shape of a hit that arrives and leaves. 149 songs passed a billion.

**Longevity beats a high peak.** Time on the chart tracks total streams closely, correlation 0.88. Peak position barely does, and in the other direction, -0.44. A song that lingers at 16th for years ends up ahead of one that reaches number 1 and drops. Believer is the extreme case: 398 weeks on the chart, never past 16, 3.1 billion streams.

The all-time top of the song table is Blinding Lights at 4.45 billion, Someone You Loved at 3.56 billion without ever going past 4th, then Shape of You at 3.55 billion with 337 weeks on the chart and 14 of them at number 1. 117 songs reached number 1 at some point, and Dance Monkey and rockstar share the longest run there at 17 weeks each.

**Being featured is a model of its own.** Drake has the most streams of any artist in the table, 104.8 billion, and 31% of that comes from records where he is the featured artist. Taylor Swift is the mirror image: 93.5 billion, with 3% from features. Bad Bunny is the most feature dependent of the big names at 38%. By feature streams alone the leaders are Drake (32.8 billion), Bad Bunny (32.7 billion), J Balvin (23.7 billion), Travis Scott (23.5 billion) and Nicki Minaj (22.6 billion).

**Reach today looks different from the all-time table.** Bruno Mars leads monthly listeners at 120.9 million, then The Weeknd at 119.6 million, Lady Gaga at 111.0 million and Billie Eilish at 107.9 million. Those four are the only artists on the list who have ever held rank 1 on listeners, and only four artists clear 100 million at all. The median artist on the list has 8.5 million. The biggest one-day jump belongs to Daniel Caesar at +3.2 million, the kind of spike a release makes, and the biggest drop to Ryan Lewis at -0.57 million.

## The dashboards

The Power BI page has total streams by artist, peak streams by song, a table of the largest artist numbers, contributions from different types of performances (lead, solo, feature), a peak against total streams scatter, cards for the most consistent artist, and the artist and song slicers that drive all of it.

The Excel dashboard on `Sheet4` works the same questions through pivot tables: the top artists by streams with their lead, solo and feature split, solo against feature for the same artists, the artists whose streams come mostly from features, the top songs by total streams, and the share of each artist's streams that came from features.

## The presentation

The deck is the walkthrough that goes with the two dashboards. It starts with how the data was collected, web scraping with Python (requests and BeautifulSoup) against the public Spotify chart tables, then shows the three tables that came out of it and the Excel data model built on them. From there it moves to the team's read of the numbers: the biggest single-week peaks, the artist with the highest daily stream count, which is Tyler, The Creator at 87 million a day, and who lived in the top 10 the longest. That last one goes to The Weeknd, 196 weeks in the top 10 across his catalogue, ahead of Drake on 188 and Ed Sheeran on 179.

Open the deck first if you want the story, the report if you want to filter the data yourself.

## Data notes

- The three CSVs are a snapshot from early November 2024. The figures are frozen at that date and the charts have moved since.
- Streams in the artist table are in millions. Drake's 104,837 is 104.8 billion.
- Known issue: the number format on the Power BI visuals abbreviates the artist totals, so Drake's 104,837 is labelled "105K". The value behind it is right, the label is wrong, and it should read as millions. The Excel dashboard shows the same figures unformatted, which is the safer one to quote. The same unit slip appears on a few slides of the deck, where figures that are in millions are written as plain counts.
- A few accented names in the song table arrived double encoded, so an n with a tilde is stored as two characters. Clean those on re-import before grouping by name.
