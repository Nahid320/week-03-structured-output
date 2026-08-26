import os

from dotenv import load_dotenv
from openai import OpenAI


load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

text = """
The company reported strong revenue growth this quarter.
However, operating expenses increased significantly,
and management warned that margins may remain under pressure.
"""

weak_prompt = f"""
Summarize this:

{text}
"""

strong_prompt = f"""
Summarize the following business update.

Requirements:
- Use exactly 2 bullet points.
- First bullet: positive development.
- Second bullet: main concern.
- Do not add information not present in the text.

Text:
{text}
"""

weak_response = client.responses.create(
    model="gpt-5.6-luna",
    input=weak_prompt
)

strong_response = client.responses.create(
    model="gpt-5.6-luna",
    input=strong_prompt
)

print("WEAK PROMPT RESULT")
print("------------------")
print(weak_response.output_text)

print("\nSTRONG PROMPT RESULT")
print("--------------------")
print(strong_response.output_text)