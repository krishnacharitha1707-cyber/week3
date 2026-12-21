
import duckdb
import pandas as pd

from fleetsense.features import build_features


def run_pipeline():

    # Step 1: Connect to DuckDB
    con = duckdb.connect("fleetsense.duckdb")

    print("Loading taxi data...")

    # Step 2: Read Parquet and count trips
    query = """
        SELECT
            PULocationID AS zone_id,
            DATE_TRUNC(
                'hour',
                tpep_pickup_datetime
            ) AS pickup_hour,
            COUNT(*) AS total_trips

        FROM read_parquet(
            'data/yellow_tripdata_2022-01.parquet'
        )

        WHERE PULocationID IS NOT NULL

        GROUP BY zone_id, pickup_hour

        ORDER BY zone_id, pickup_hour
    """

    df = con.execute(query).df()

    print("Taxi data loaded successfully!")

    # Step 3: Complete missing hours
    df["pickup_hour"] = pd.to_datetime(df["pickup_hour"])

    zones = df["zone_id"].unique()

    hours = pd.date_range(
        df["pickup_hour"].min(),
        df["pickup_hour"].max(),
        freq="h"
    )

    full_index = pd.MultiIndex.from_product(
        [zones, hours],
        names=["zone_id", "pickup_hour"]
    )

    df = (
        df.set_index(["zone_id", "pickup_hour"])
        .reindex(full_index, fill_value=0)
        .reset_index()
    )

    # Step 4: Generate features
    print("Generating features...")

    df = build_features(df)

    # Step 5: Save feature table
    con.register("feature_data", df)

    con.execute("""
        CREATE OR REPLACE TABLE zone_hour_features AS
        SELECT * FROM feature_data
    """)

    con.close()

    print("Feature table created successfully!")
    print("Table name: zone_hour_features")


if __name__ == "__main__":
    run_pipeline()
