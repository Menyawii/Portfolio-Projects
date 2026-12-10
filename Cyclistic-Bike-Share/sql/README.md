# sql/

`extraction_code.sql` is the BigQuery query that builds the aggregated table, of which
[`../data/target_table_sample.csv`](../data/target_table_sample.csv) is a sample. It joins trips to
zip boundaries, weather and a zip-to-neighborhood lookup, buckets duration into 10-minute steps, and
aggregates. Each clause carries a one-line comment saying what it does.
