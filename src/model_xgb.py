import pandas as pd
from xgboost import XGBRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error

def train_xgb(df):

    # Drop unnecessary columns
    X = df.drop(["qty_sold", "date"], axis=1)
    y = df["qty_sold"]

    # Train-test split
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, shuffle=False
    )

    # Model
    model = XGBRegressor(
        n_estimators=200,
        learning_rate=0.05,
        max_depth=6,
        random_state=42,
        n_jobs=-1
    )

    model.fit(X_train, y_train)

    # Predictions
    preds = model.predict(X_test)

    # Evaluation
    mae = mean_absolute_error(y_test, preds)

    print(f"MAE: {mae:.2f}")

    return model, X_test, y_test, preds