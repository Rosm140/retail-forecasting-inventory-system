import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error


def train_model(df):
    print("🚀 Training forecasting model...")

    # Features
    features = [
        "lag_1",
        "lag_7",
        "rolling_mean_7",
        "rolling_mean_14",
        "day_of_week",
        "month",
        "promotion",
        "price"
    ]

    target = "sales"

    X = df[features]
    y = df[target]

    # Train-test split (time-based would be better, but this is okay for now)
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, shuffle=False
    )

    model = RandomForestRegressor(
        n_estimators=100,
        random_state=42
    )

    model.fit(X_train, y_train)

    predictions = model.predict(X_test)

    mae = mean_absolute_error(y_test, predictions)

    print(f"✅ Model trained successfully!")
    print(f"📉 MAE: {mae:.2f}")

    return model, X_test, y_test, predictions


def save_forecast(X_test, predictions):
    df_pred = X_test.copy()
    df_pred["predicted_sales"] = predictions

    df_pred.to_csv("outputs/forecast.csv", index=False)
    print("📁 Forecast saved to outputs/forecast.csv")


if __name__ == "__main__":
    from data_loader import load_data, basic_checks, remove_stockout_bias, preprocess_data
    from feature_engineering import create_features
    import os

    os.makedirs("outputs", exist_ok=True)

    df = load_data()
    df = basic_checks(df)
    df = remove_stockout_bias(df)
    df = preprocess_data(df)
    df = create_features(df)

    model, X_test, y_test, predictions = train_model(df)
    save_forecast(X_test, predictions)