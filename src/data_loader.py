import pandas as pd

def load_data(path="data/retail_data.csv"):
    print("📥 Loading dataset...")

    df = pd.read_csv(path, parse_dates=["date"])

    print("✅ Data loaded successfully!")
    print(df.head())

    return df


def basic_checks(df):
    print("\n🔍 Running basic checks...")

    # Check shape
    print(f"Shape: {df.shape}")

    # Check missing values
    print("\nMissing values:")
    print(df.isnull().sum())

    # Check duplicates
    duplicates = df.duplicated().sum()
    print(f"\nDuplicates: {duplicates}")

    # Check negative sales
    neg_sales = (df["sales"] < 0).sum()
    print(f"\nNegative sales values: {neg_sales}")

    print("✅ Basic checks completed!")

    return df


def remove_stockout_bias(df):
    print("\n⚠ Removing stockout bias...")

    if "stockout_flag" in df.columns:
        before = len(df)
        df = df[df["stockout_flag"] == 0].copy()
        after = len(df)

        print(f"Removed {before - after} rows with stockouts")

    print("✅ Clean demand data ready!")

    return df


def preprocess_data(df):
    print("\n🧹 Preprocessing data...")

    # Fill missing values
    df.fillna(0, inplace=True)

    # Ensure sorting
    df = df.sort_values(by=["store_id", "product_id", "date"])

    # Add time features
    df["day_of_week"] = df["date"].dt.dayofweek
    df["month"] = df["date"].dt.month

    print("✅ Preprocessing completed!")

    return df


if __name__ == "__main__":
    df = load_data()
    df = basic_checks(df)
    df = remove_stockout_bias(df)
    df = preprocess_data(df)

    print("\n📊 Final dataset preview:")
    print(df.head())