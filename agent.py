import re

from database import already_refunded, find_order, save_decision, show_decisions
from reader import read_email

def number_is_in_email(order_id, email):
    numbers = re.findall(r"\d+", email)
    return str(order_id) in numbers

def ask_boss(order):
    print(f"{order['customer']} wants {order['price']} EUR back for: {order['product']}")
    answer = input("Approve? (y/n): ")

    if answer.strip().lower() == "y":
        return f"Refund of {order['price']} EUR approved."
    return "Refund rejected by the boss."

def check_refund(order):
    if already_refunded(order["order_id"]):
        return "Refund refused: this order was already refunded."
    if order["days_since_delivery"] <= 14:
        return ask_boss(order)
    return "Refund refused: more than 14 days since delivery."

def handle_email(email):
    info = read_email(email)

    if info.request_type == "other":
        return "Forward to a human: general question."

    if info.order_id is None or not number_is_in_email(info.order_id, email):
        return "Ask the customer for the order number."

    order = find_order(info.order_id)
    if order is None:
        return f"Order {info.order_id} does not exist."

    if info.request_type == "refund":
        result = check_refund(order)
        save_decision(order["order_id"], result)
        return result

    return f"{info.request_type}: {order}"

if __name__ == "__main__":
    print(handle_email("What are your opening hours?"))
    print(handle_email("I want a refund, my cup is broken."))
    print(handle_email("My order 1050 is broken. I want my money back."))
    print("--- All decisions ---")
    show_decisions()
