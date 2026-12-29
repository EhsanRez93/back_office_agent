# Back-office agent

An AI agent that handles refund emails for a small online shop.

## How it works
1. A local AI model reads the email and extracts the request and order number.
2. Normal code checks that the order number is really in the email.
3. It looks up the order and checks the 14-day refund rule.
4. A human approves or rejects the refund.
5. Every decision is saved, and an order can't be refunded twice.

## Run it
1. Install Ollama and run `ollama pull llama3.2`
2. `pip install -r requirements.txt`
3. `python database.py`
4. `python agent.py`

All data is fake.