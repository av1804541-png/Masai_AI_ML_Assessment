
import joblib
import pandas as pd

MODEL_PATH = "models/random_forest_v1.pkl"
DATA_PATH = "data/processed/orders_model.csv"
THRESHOLD = 0.5

model = joblib.load(MODEL_PATH)

# Exact 36 feature names used during training
feature_columns = list(model.feature_names_in_)

def predict_one(order_dict):
    input_df = pd.DataFrame([order_dict])
    input_df = input_df.reindex(columns=feature_columns, fill_value=0)

    probability = model.predict_proba(input_df)[0][1]
    prediction = int(probability >= THRESHOLD)

    return {
        "refund_risk_probability": float(probability),
        "refund_risk_prediction": prediction,
        "risk_level": "High" if prediction == 1 else "Low"
    }

def predict_batch(input_csv, output_csv):
    data = pd.read_csv(input_csv)

    X = data.reindex(columns=feature_columns, fill_value=0)
    probabilities = model.predict_proba(X)[:, 1]

    data["refund_risk_probability"] = probabilities
    data["refund_risk_prediction"] = (
        probabilities >= THRESHOLD
    ).astype(int)

    data.to_csv(output_csv, index=False)
    return data
