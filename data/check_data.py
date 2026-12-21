
import duckdb

con = duckdb.connect("fleetsense.duckdb")

query = """
SELECT
    PULocationID AS zone_id,
    DATE_TRUNC('hour', tpep_pickup_datetime) AS pickup_hour,
    COUNT(*) AS total_trips
FROM read_parquet('data/yellow_tripdata_2022-01.parquet')
GROUP BY zone_id, pickup_hour
ORDER BY zone_id, pickup_hour
LIMIT 10
"""

df = con.execute(query).df()

print(df)

con.close()
