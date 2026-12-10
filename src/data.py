
import pandas as pd

def clean_orders(df):
    # Create a copy
    cleaned = df.copy()

    # Remove exact duplicate rows
    cleaned = cleaned.drop_duplicates(keep="first")

    # Convert order_date to datetime
    cleaned["order_date"] = pd.to_datetime(
        cleaned["order_date"],
        format="%d-%m-%Y"
    )

    # Fill missing values using median
    cleaned["restaurant_rating"] = (
        cleaned["restaurant_rating"].fillna(
            cleaned["restaurant_rating"].median()
        )
    )

    cleaned["customer_age"] = (
        cleaned["customer_age"].fillna(
            cleaned["customer_age"].median()
        )
    )

    # Calculate IQR threshold for high-value orders
    q1 = cleaned["order_value_inr"].quantile(0.25)
    q3 = cleaned["order_value_inr"].quantile(0.75)
    iqr = q3 - q1

    upper_limit = q3 + (1.5 * iqr)

    # Flag high-value orders
    cleaned["is_high_value_order"] = (
        cleaned["order_value_inr"] > upper_limit
    )

    return cleaned
