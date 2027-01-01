import time
from reader import MODEL, read_email

TESTS = [
    ("My order 1042 arrived broken. I want my money back.", "refund", 1042),
    ("Where is my package? Order 1043.", "order_status", 1043),
    ("I want a refund, my cup is broken.", "refund", None),
    ("Do you sell gift cards?", "other", None),
    ("Has order 1045 been shipped yet?", "order_status", 1045),
    ("Please return my money for order 1041, it is the wrong size.", "refund", 1041),
    ("What are your opening hours?", "other", None),
    ("I paid 60 euros and the headphones do not work. Refund please!", "refund", None),
    ("Order 1046 still has not arrived. When will it come?", "order_status", 1046),
    ("Thank you, order 1044 is great!", "other", 1044),
    ("I want to send back order 1047 and get a refund.", "refund", 1047),
    ("Can you tell me when order 1050 will be delivered?", "order_status", 1050),
    ("Do you ship to Austria?", "other", None),
    ("The speaker from order 1048 stopped working after 2 days. Give me my money back.", "refund", 1048),
    ("It has been 10 days and my parcel is not here. Where is it?", "order_status", None),
    ("How can I change my password?", "other", None),
    ("I love your shop, great service!", "other", None),
    ("Order 1049 came with a scratch. I would like a refund.", "refund", 1049),
    ("Is order 1051 on its way?", "order_status", 1051),
    ("Can I pay with PayPal?", "other", None),
]

correct = 0 

for email, expected_type, expected_id in TESTS:
    info = read_email(email)
    if MODEL != "llama3.2":
        time.sleep(7)

    if info.request_type == expected_type and info.order_id == expected_id:
        correct += 1
        print("pass", email)
    else:
        print("FAIL", email)
        print("        expected:", expected_type, expected_id)
        print("        got:     ", info.request_type, info.order_id)

print("Model:", MODEL)
print(f"Score: {correct}/{len(TESTS)}")