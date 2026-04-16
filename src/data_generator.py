import pandas as pd
import numpy as np

def generate_retail_data(num_stores=3, num_items=10, days=180):
    np.random.seed(42)

    date_range = pd.date_range(end=pd.Timestamp.today(), periods=days)

    data = []

    for store in range(1, num_stores + 1):
        for item in range(1, num_items + 1):

            base_demand = np.random.randint(20, 100)

            for date in date_range:

                # Seasonality (weekly)
                seasonality = 10 * np.sin(2 * np.pi * date.dayofyear / 7)

                # Trend
                trend = 0.05 * (date - date_range[0]).days

                # Noise
                noise = np.random.normal(0, 5)

                # Promotion
                promo = np.random.choice([0, 1], p=[0.8, 0.2])
                promo_effect = promo * np.random.randint(5, 20)

                qty = max(0, base_demand + seasonality + trend + noise + promo_effect)

                data.append([
                    date,
                    store,
                    item,
                    int(qty),
                    promo
                ])

    df = pd.DataFrame(data, columns=[
        "date", "store_id", "item_id", "qty_sold", "on_promo"
    ])

    return df


if __name__ == "__main__":
    df = generate_retail_data()
    df.to_csv("data/raw/retail_data.csv", index=False)
    print("Dataset created!")