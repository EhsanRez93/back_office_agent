# Back-office agent

![Tests](https://github.com/EhsanRez93/back_office_agent/actions/workflows/tests.yml/badge.svg)

An AI agent that handles refund emails for a small online shop.
![The agent asks a human to approve a refund](screenshot.png)

## How it works
1. 1. An AI model reads the email and extracts the request and order number. The demo uses gpt-oss-20b on Groq. On your own computer it can use Llama 3.2 with Ollama.
2. Normal code checks that the order number is really in the email.
3. It looks up the order and checks the 14-day refund rule.
4. A human approves or rejects the refund.
5. Every decision is saved, and an order can't be refunded twice.

## Test results
| Test set | Score |
|---|---|
| First 10 emails, original instructions | 7/10 |
| First 10 emails, improved instructions | 9/10 |
| 10 new emails, never used for tuning | 10/10 |
| All 20 emails: Llama 3.2 / gpt-oss-20b | 19/20 / 20/20 |

Known weak spot: 
## Known limits
- It missed the order number in a thank-you email.
- It does not check that the sender really owns the order.
Run the tests with `python evaluate.py`.
The refund rules have their own automatic tests, which don't need the AI: `python -m pytest`

## Run it
1. Install Ollama and run `ollama pull llama3.2`
2. `pip install -r requirements.txt`
3. `python database.py`
4. `streamlit run app.py`

**[Try the live demo](https://back-office-agent.streamlit.app/)**

All data is fake.