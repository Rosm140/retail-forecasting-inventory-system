import pandas as pd
import numpy as np

def generate_retail_data(
    num_days=180,
    num_stores=3,
    num_products=5,
    seed=42
):
    np.random.seed(seed)

    dates = pd.date_range(start="2023-01-01", periods=num_days)

    data = []

    categories = ["Electronics", "Grocery", "Clothing"]

    for store in range(1, num_stores + 1):
        for product in range(1, num_products + 1):

            base_demand = np.random.randint(20, 100)
            price = np.random.randint(100, 1000)
            category = np.random.choice(categories)

            for date in dates:

                # 📅 Weekly seasonality
                day_of_week = date.weekday()
                seasonal_factor = 1.2 if day_of_week in [5, 6] else 1.0

                # 🎯 Promotion effect
                promo = np.random.choice([0, 1], p=[0.8, 0.2])
                promo_boost = 1.5 if promo == 1 else 1.0

                # 📈 Random noise
                noise = np.random.normal(0, 5)

                # 📊 Demand calculation
                demand = base_demand * seasonal_factor * promo_boost + noise
                demand = max(0, int(demand))

                # 📦 Stock simulation
                stock = np.random.randint(50, 200)

                stockout_flag = 1 if demand > stock else 0
                sales = stock if stockout_flag else demand

                data.append([
                    date,
                    f"S{store}",
                    f"P{product}",
                    category,
                    price,
                    promo,
                    sales,
                    stock,
                    stockout_flag
                ])

    df = pd.DataFrame(data, columns=[
        "date", "store_id", "product_id", "category",
        "price", "promotion", "sales", "stock", "stockout_flag"
    ])

    return df


if __name__ == "__main__":
    df = generate_retail_data()
    df.to_csv("data/retail_data.csv", index=False)
    print("✅ Dataset generated successfully!")
    print(df.head())