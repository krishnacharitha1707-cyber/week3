
import pandas as pd
import holidays


# 1. Create Lag Features
def create_lag_features(df):

    df = df.sort_values(
        ["zone_id", "pickup_hour"]
    ).copy()

    grouped = df.groupby("zone_id")["total_trips"]

    df["lag_1"] = grouped.shift(1)
    df["lag_24"] = grouped.shift(24)

    return df


# 2. Create Rolling Features
def create_rolling_features(df):

    df = df.sort_values(
        ["zone_id", "pickup_hour"]
    ).copy()

    grouped = df.groupby("zone_id")["total_trips"]

    df["rolling_mean_3"] = grouped.transform(
        lambda x: x.shift(1).rolling(3).mean()
    )

    df["rolling_mean_24"] = grouped.transform(
        lambda x: x.shift(1).rolling(24).mean()
    )

    return df


# 3. Create Calendar Features
def create_calendar_features(df):

    df = df.copy()

    df["hour"] = df["pickup_hour"].dt.hour
    df["day"] = df["pickup_hour"].dt.day
    df["month"] = df["pickup_hour"].dt.month
    df["year"] = df["pickup_hour"].dt.year

    df["day_of_week"] = df["pickup_hour"].dt.dayofweek

    df["is_weekend"] = (
        df["day_of_week"] >= 5
    ).astype(int)

    return df


# 4. Create Holiday Features
def create_holiday_features(df):

    df = df.copy()

    ny_holidays = holidays.US(subdiv="NY")

    df["is_holiday"] = (
        df["pickup_hour"].dt.date
        .isin(ny_holidays)
        .astype(int)
    )

    return df


# 5. Combine All Features
def build_features(df):

    df = create_lag_features(df)
    df = create_rolling_features(df)
    df = create_calendar_features(df)
    df = create_holiday_features(df)

    return df
