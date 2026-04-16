import pandas as pd
from statsmodels.tsa.arima.model import ARIMA


def train_arima(df):
    print("📈 Training ARIMA model...")

    # Use one product-store for simplicity
    df = df[(df["store_id"] == "S1") & (df["product_id"] == "P1")]

    df = df.sort_values("date")

    series = df.set_index("date")["sales"]

    model = ARIMA(series, order=(5, 1, 0))
    model_fit = model.fit()

    forecast = model_fit.forecast(steps=7)

    print("🔮 Forecast:")
    print(forecast)

    return forecast


if __name__ == "__main__":
    from data_loader import load_data, remove_stockout_bias, preprocess_data

    df = load_data()
    df = remove_stockout_bias(df)
    df = preprocess_data(df)

    train_arima(df)