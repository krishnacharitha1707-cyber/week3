
import pandas as pd

from fleetsense.features import (
    create_lag_features,
    create_rolling_features,
    create_calendar_features,
    create_holiday_features,
    build_features
)


def sample_data():

    return pd.DataFrame({
        "zone_id": [1] * 30,
        "pickup_hour": pd.date_range(
            "2025-01-01",
            periods=30,
            freq="h"
        ),
        "total_trips": list(range(10, 40))
    })


def test_lag_features():

    df = create_lag_features(sample_data())

    assert df.loc[1, "lag_1"] == 10
    assert df.loc[24, "lag_24"] == 10


def test_rolling_features():

    df = create_rolling_features(sample_data())

    assert df.loc[3, "rolling_mean_3"] == 11
    assert df.loc[24, "rolling_mean_24"] == 21.5


def test_calendar_features():

    df = create_calendar_features(sample_data())

    assert df.loc[0, "hour"] == 0
    assert df.loc[0, "day"] == 1
    assert df.loc[0, "month"] == 1
    assert df.loc[0, "year"] == 2025
    assert df.loc[0, "day_of_week"] == 2


def test_holiday_features():

    df = create_holiday_features(sample_data())

    assert df.loc[0, "is_holiday"] == 1
    assert df.loc[24, "is_holiday"] == 0


def test_build_features():

    df = build_features(sample_data())

    expected_columns = [
        "lag_1",
        "lag_24",
        "lag_168",
        "rolling_mean_3",
        "rolling_mean_24",
        "rolling_mean_168",
        "hour",
        "day",
        "month",
        "year",
        "day_of_week",
        "is_weekend",
        "is_holiday"
    ]

    for column in expected_columns:
        assert column in df.columns
