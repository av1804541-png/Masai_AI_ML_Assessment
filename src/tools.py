
import pandas as pd
import uuid

ORDERS_PATH = "data/processed/orders_clean.csv"

def get_order_details(order_id):
    orders = pd.read_csv(ORDERS_PATH)
    result = orders[orders["order_id"].astype(str) == str(order_id)]

    if result.empty:
        return {"error": "Order not found"}

    return result.iloc[0].to_dict()


def check_refund_status(order_id):
    order = get_order_details(order_id)

    if "error" in order:
        return order

    return {
        "order_id": order_id,
        "refund_requested": order["refund_requested"],
        "status": "Refund requested" if order["refund_requested"] == 1 else "No refund request recorded"
    }


def check_delivery_status(order_id):
    order = get_order_details(order_id)

    if "error" in order:
        return order

    return {
        "order_id": order_id,
        "promised_eta_min": order["promised_eta_min"],
        "actual_delivery_min": order["actual_delivery_min"],
        "delay_min": max(
            0,
            order["actual_delivery_min"] - order["promised_eta_min"]
        )
    }


def create_support_ticket(order_id, issue):
    return {
        "ticket_id": str(uuid.uuid4())[:8],
        "order_id": order_id,
        "issue": issue,
        "status": "Created"
    }
