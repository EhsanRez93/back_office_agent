from typing import Literal, Optional

from openai import OpenAI
from pydantic import BaseModel

client = OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")
MODEL = "llama3.2"


class EmailInfo(BaseModel):
    request_type: Literal["refund", "order_status", "other"]
    order_id: Optional[int]
    reason: str

INSTRUCTIONS = """You read customer emails for an online shop.
Fill in the form using only facts from the email.
If there is no order number, set order_id to null.
Write the reason in a few words."""

def read_email(email):
    reply = client.chat.completions.parse(
        model=MODEL,
        messages=[
            {"role": "system", "content": INSTRUCTIONS},
            {"role": "user", "content": email},

        ],
        response_format=EmailInfo,
        temperature=0,
    )
    return reply.choices[0].message.parsed

if __name__ == "__main__":
    info = read_email("I want a refund, my cup is broken.")
    print(info)
    print(info.order_id)
