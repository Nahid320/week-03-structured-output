import os

from dotenv import load_dotenv
from openai import OpenAI


load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

ticket = """
I upgraded yesterday, but my account still shows the free plan.
"""

zero_shot = f"""
Classify the following support ticket into exactly one category:

- billing
- technical
- account
- other

Ticket:
{ticket}

Return only the category.
"""

few_shot = f"""
Classify support tickets into exactly one category:

billing:
Problems involving charges, payments, invoices, or subscriptions.

technical:
Problems with software functionality, errors, crashes, or performance.

account:
Problems involving login, profile, permissions, or account access.

other:
Anything that does not fit the categories above.

Examples:

Ticket: "My credit card was charged twice."
Category: billing

Ticket: "The application crashes whenever I upload a PDF."
Category: technical

Ticket: "I cannot reset my password."
Category: account

Now classify:

Ticket:
{ticket}

Return only the category.
"""

zero_response = client.responses.create(
    model="gpt-5.6-luna",
    input=zero_shot
)

few_response = client.responses.create(
    model="gpt-5.6-luna",
    input=few_shot
)

print("ZERO-SHOT:")
print(zero_response.output_text)

print("\nFEW-SHOT:")
print(few_response.output_text)