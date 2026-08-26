import os
from typing import Literal

from dotenv import load_dotenv
from openai import OpenAI
from pydantic import BaseModel, Field


load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


class TicketClassification(BaseModel):
    category: Literal["billing", "technical", "account", "other"]
    confidence: float = Field(ge=0, le=1)
    reason: str


ticket = input("Enter support ticket: ")


instructions = """
Classify the support ticket into exactly one category:

billing:
Charges, payments, invoices, subscriptions, or plan purchases.

technical:
Software errors, crashes, bugs, performance, or functionality.

account:
Login, password, profile, permissions, or account access.

other:
Anything that does not fit the categories above.

Examples:

Ticket: "My credit card was charged twice."
Category: billing

Ticket: "The application crashes when I upload a PDF."
Category: technical

Ticket: "I cannot reset my password."
Category: account

Base the classification only on the ticket.
"""


response = client.responses.parse(
    model="gpt-5.6-luna",
    instructions=instructions,
    input=ticket,
    text_format=TicketClassification
)


result = response.output_parsed

print("\nCategory:", result.category)
print("Confidence:", result.confidence)
print("Reason:", result.reason)
if result.confidence < 0.70:
    print("Action: Send for human review.")
else:
    print("Action: Accept automatic classification.")