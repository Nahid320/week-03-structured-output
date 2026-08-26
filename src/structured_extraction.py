import os

from dotenv import load_dotenv
from openai import OpenAI
from pydantic import BaseModel, Field, ValidationError
from typing import Literal


load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


class BusinessUpdate(BaseModel):
    company: str
    positive_development: str
    main_concern: str
    outlook: Literal["positive", "neutral", "negative"] | None
    confidence: float = Field(ge=0, le=1)


#text = """
#Northstar Robotics reported a 22% increase in quarterly revenue,
#driven by strong demand for its warehouse automation systems.
#However, component costs increased substantially and operating
#margins declined. Management expects demand to remain strong
#during the next two quarters.
#"""
text = """
Northstar Robotics reported a 22% increase in quarterly revenue.
Component costs also increased significantly.
"""

try:
    response = client.responses.parse(
        model="gpt-5.6-luna",
        input=[
            {
                "role": "system",
                "content": (
                    "Extract information only if it is explicitly stated in the provided text. "
                    "Do not infer an outlook from revenue, costs, or other business indicators. "
                    "For outlook, classify it as positive, neutral, or negative only if the text "
                    "contains an explicit forward-looking statement or management outlook. "
                    "If no explicit outlook is stated, return null. "
                    "Return confidence between 0 and 1."
                )
                
                #"content": (
                    #"Extract the requested information from the business update. "
                    #"Classify the outlook as positive, neutral, or negative. "
                    #"Return confidence between 0 and 1."
                #)
            },
            {
                "role": "user",
                "content": text
            }
        ],
        text_format=BusinessUpdate
    )


    result = response.output_parsed

    print("Company:", result.company)
    print("Positive development:", result.positive_development)
    print("Main concern:", result.main_concern)
    print("Outlook:", result.outlook)
    print("Confidence:", result.confidence)

    '''result_dict = result.model_dump()

    print("\nAs dictionary:")
    print(result_dict)

    print("\nAs JSON:")
    print(result.model_dump_json(indent=2))'''
    
except ValidationError as error:
    print("The model output did not match the expected schema.")
    print(error)