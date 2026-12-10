
from src.tools import (
    get_order_details,
    check_refund_status,
    check_delivery_status,
    create_support_ticket
)
from src.memory import ConversationMemory
import re

class CareAgent:

    def __init__(self):
        self.memory = ConversationMemory()

    def perceive(self, message):
        order_match = re.search(r"ORD\d+", message, re.I)

        # Reuse previous order ID unless explicitly omitted
        if order_match:
            order_id = order_match.group(0)
        elif "without an order id" in message.lower():
            order_id = None
        else:
            order_id = None
            for item in reversed(self.memory.get_history()[:-1]):
                if item["role"] == "user":
                    previous = re.search(r"ORD\d+", item["message"], re.I)
                    if previous:
                        order_id = previous.group(0)
                        break

        return {"message": message, "order_id": order_id}

    def reason(self, message):
        text = message.lower()

        if "ticket" in text or "complaint" in text:
            return "ticket"
        if "refund" in text:
            return "refund"
        if "deliver" in text or "late" in text or "delay" in text:
            return "delivery"
        if "detail" in text or "order status" in text:
            return "order_details"

        return "unknown"

    def act(self, action, order_id, message):
        if action == "unknown":
            return {"error": "I could not identify your request."}
        if not order_id:
            return {"error": "Please provide a valid order ID."}
        if action == "refund":
            return check_refund_status(order_id)
        if action == "delivery":
            return check_delivery_status(order_id)
        if action == "order_details":
            return get_order_details(order_id)
        if action == "ticket":
            return create_support_ticket(order_id, message)

    def run(self, message):
        self.memory.add_message("user", message)
        perceived = self.perceive(message)
        action = self.reason(message)
        result = self.act(action, perceived["order_id"], message)
        response = str(result)
        self.memory.add_message("assistant", response)

        return {
            "perceived": perceived,
            "action": action,
            "observation": result,
            "response": response
        }
