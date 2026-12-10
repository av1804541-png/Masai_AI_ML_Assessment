
import os
import joblib
import pandas as pd

from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score


def build_segments(orders_features):

    # Create customer-level dataset
    customer_data = (
        orders_features.groupby("customer_id")
        .agg({
            "orders_last_90d": "first",
            "avg_order_value_inr": "first",
            "customer_tenure_days": "first"
        })
        .reset_index()
    )

    # Select clustering features
    columns = [
        "orders_last_90d",
        "avg_order_value_inr",
        "customer_tenure_days"
    ]

    X = customer_data[columns]

    # Standardize features
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    # Evaluate K = 2 to 6
    evaluation = []

    for k in range(2, 7):

        model = KMeans(
            n_clusters=k,
            random_state=42,
            n_init=10
        )

        labels = model.fit_predict(X_scaled)

        evaluation.append({
            "K": k,
            "Inertia": model.inertia_,
            "Silhouette": silhouette_score(
                X_scaled, labels
            )
        })

    evaluation_df = pd.DataFrame(evaluation)

    # Select K = 3 based on evaluation
    final_model = KMeans(
        n_clusters=3,
        random_state=42,
        n_init=10
    )

    customer_data["segment"] = (
        final_model.fit_predict(X_scaled)
    )

    # Create customer-to-segment mapping
    segment_map = customer_data[
        ["customer_id", "segment"]
    ]

    # Create segment profile
    profile = customer_data.groupby("segment").agg(
        customer_count=("customer_id", "count"),
        avg_orders=("orders_last_90d", "mean"),
        avg_order_value=("avg_order_value_inr", "mean"),
        avg_tenure=("customer_tenure_days", "mean")
    )

    profile["customer_percentage"] = (
        profile["customer_count"]
        / len(customer_data) * 100
    )

    # Save files
    os.makedirs("data/processed", exist_ok=True)
    os.makedirs("models", exist_ok=True)

    customer_data.to_csv(
        "data/processed/customer_segments.csv",
        index=False
    )

    segment_map.to_csv(
        "data/processed/customer_segment_map.csv",
        index=False
    )

    joblib.dump(
        {
            "scaler": scaler,
            "kmeans": final_model,
            "columns": columns
        },
        "models/segmenter.pkl"
    )

    return customer_data, evaluation_df, profile
