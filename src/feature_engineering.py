import pandas as pd

def create_features(df):
    df = df.sort_values(["store_id", "item_id", "date"])

    # Convert date
    df["date"] = pd.to_datetime(df["date"])

    # Time-based features
    df["day_of_week"] = df["date"].dt.dayofweek
    df["week"] = df["date"].dt.isocalendar().week.astype(int)
    df["month"] = df["date"].dt.month

    # Lag features (VERY IMPORTANT)
    df["lag_1"] = df.groupby(["store_id", "item_id"])["qty_sold"].shift(1)
    df["lag_7"] = df.groupby(["store_id", "item_id"])["qty_sold"].shift(7)
    df["lag_14"] = df.groupby(["store_id", "item_id"])["qty_sold"].shift(14)

    # Rolling features
    df["rolling_mean_7"] = df.groupby(["store_id", "item_id"])["qty_sold"].shift(1).rolling(7).mean()
    df["rolling_std_7"] = df.groupby(["store_id", "item_id"])["qty_sold"].shift(1).rolling(7).std()

    # Drop missing values
    df = df.dropna()

    return df