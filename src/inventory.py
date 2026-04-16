import pandas as pd
import numpy as np


def calculate_inventory(df):
    print("📦 Calculating inventory metrics...")

    results = []

    grouped = df.groupby(["store_id", "product_id"])

    for (store, product), group in grouped:

        avg_demand = group["sales"].mean()
        std_demand = group["sales"].std()

        # Assumptions (can be improved later)
        lead_time = 7  # days
        service_level_z = 1.65  # 95% service
        ordering_cost = 50
        holding_cost = 2

        # Safety Stock
        safety_stock = service_level_z * std_demand * np.sqrt(lead_time)

        # Reorder Point
        reorder_point = (avg_demand * lead_time) + safety_stock

        # EOQ
        annual_demand = avg_demand * 365
        eoq = np.sqrt((2 * annual_demand * ordering_cost) / holding_cost)

        results.append([
            store,
            product,
            round(avg_demand, 2),
            round(safety_stock, 2),
            round(reorder_point, 2),
            round(eoq, 2)
        ])

    df_inventory = pd.DataFrame(results, columns=[
        "store_id",
        "product_id",
        "avg_demand",
        "safety_stock",
        "reorder_point",
        "EOQ"
    ])

    print("✅ Inventory calculation completed!")
    print(df_inventory.head())

    return df_inventory


def save_inventory(df_inventory):
    df_inventory.to_csv("outputs/inventory_plan.csv", index=False)
    print("📁 Inventory plan saved to outputs/inventory_plan.csv")


if __name__ == "__main__":
    from data_loader import load_data, basic_checks, remove_stockout_bias, preprocess_data

    import os
    os.makedirs("outputs", exist_ok=True)

    df = load_data()
    df = basic_checks(df)
    df = remove_stockout_bias(df)
    df = preprocess_data(df)

    df_inventory = calculate_inventory(df)
    save_inventory(df_inventory)