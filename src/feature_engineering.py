import pandas as pd


def create_features(df):
    print("⚙ Creating features...")

    df = df.copy()

    # Sort properly (VERY IMPORTANT)
    df = df.sort_values(by=["store_id", "product_id", "date"])

    # 🔁 Group by each product-store
    grouped = df.groupby(["store_id", "product_id"])

    # 📊 Lag features (past demand)
    df["lag_1"] = grouped["sales"].shift(1)
    df["lag_7"] = grouped["sales"].shift(7)

    # 📈 Rolling averages
    df["rolling_mean_7"] = grouped["sales"].shift(1).rolling(7).mean()
    df["rolling_mean_14"] = grouped["sales"].shift(1).rolling(14).mean()

    # 📅 Time-based features already added:
    # day_of_week, month

    # Drop rows with NaN (due to lag)
    df = df.dropna()

    print("✅ Feature engineering completed!")
    print(df.head())

    return df


if __name__ == "__main__":
    from data_loader import load_data, basic_checks, remove_stockout_bias, preprocess_data

    df = load_data()
    df = basic_checks(df)
    df = remove_stockout_bias(df)
    df = preprocess_data(df)

    df = create_features(df)

    print("\n📊 Final dataset with features:")
    print(df.head())