import re

from database import already_refunded, find_order, save_decision, show_decisions
from reader import read_email

def number_is_in_email(order_id, email):
    numbers = re.findall(r"\d+", email)
    return str(order_id) in numbers

def review_email(email):
    info = read_email(email)

    if info.request_type == "other":
        return "Forward to a human: general question.", None

    if info.order_id is None or not number_is_in_email(info.order_id, email):
        return "Ask the customer for the order number.", None

    order = find_order(info.order_id)
    if order is None:
        return f"Order {info.order_id} does not exist.", None

    if info.request_type == "order_status":
        return f"Our records say order {order['order_id']} was delivered {order['days_since_delivery']} days ago. If the customer did not get it, forward to a human.", None
    if already_refunded(order["order_id"]):
        message = "Refund refused: this order was already refunded."
        save_decision(order["order_id"], "refused", message)
        return message, None

    if order["days_since_delivery"] > 14:
        message = "Refund refused: more than 14 days since delivery."
        save_decision(order["order_id"], "refused", message)
        return message, None

    return "This refund needs your approval.", order

if __name__ == "__main__":
    print(review_email("What are your opening hours?"))
    print(review_email("My order 1046 is broken. I want my money back."))
    print("--- All decisions ---")
    show_decisions()