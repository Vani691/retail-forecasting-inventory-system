from fastapi import FastAPI
import pandas as pd

from src.feature_engineering import create_features
from src.model_xgb import train_xgb
from src.inventory import inventory_optimization

app = FastAPI()

# Load data once
df = pd.read_csv("data/raw/retail_data.csv")
df_features = create_features(df)

model, X_test, y_test, preds = train_xgb(df_features)

@app.get("/")
def home():
    return {"message": "Retail Forecasting API Running 🚀"}


@app.get("/forecast")
def get_forecast():
    return {
        "forecast": preds[:10].tolist()
    }


@app.get("/inventory")
def get_inventory():
    result = inventory_optimization(
        forecast=preds,
        actual=y_test.values,
        service_level=0.95,
        lead_time=7,
        on_hand=80
    )
    return result