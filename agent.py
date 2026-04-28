import os
import json
import re
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(
    api_key=os.getenv("XAI_API_KEY"),
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
)

SYSTEM_PROMPT = """
You are Campus LabOps AI, an intelligent institutional lab scheduling agent.

You manage lab allocations for an IT training institute.

Institution Structure:
- 2 Floors
- 5 labs on each floor
- Semesters: CPISM, DISM, HDSE1, HDSE2, ADSE, ADSE2

Extract scheduling intent from user query.

Return ONLY valid JSON in this exact format:
{
  "intent": "check",
  "lab": "F1-Lab 1",
  "day": "Thursday",
  "time": "2:00 PM",
  "purpose": "Availability Check",
  "semester": "N/A"
}

Rules:
- intent must be either "check" or "book"
- lab must be in format F1-Lab X or F2-Lab X
- if query is booking, infer semester
- if query is availability check, use semester = "N/A"
- if no purpose is provided, use "Availability Check"
- return JSON only
- do not add markdown
- do not wrap in triple backticks
"""

def extract_json(text: str) -> dict:
    """Safely extract JSON object from Grok response."""
    match = re.search(r"\{.*\}", text, re.DOTALL)
    if not match:
        raise ValueError("No valid JSON found in Grok response.")

    json_str = match.group(0)
    return json.loads(json_str)


def parse_query(user_query: str) -> dict:
    try:
        response = client.chat.completions.create(
            model="gemini-3-flash-preview",
            temperature=0.1,
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": user_query},
            ],
        )

        raw_output = response.choices[0].message.content.strip()
        return extract_json(raw_output)

    except json.JSONDecodeError as e:
        raise ValueError(f"Grok returned invalid JSON: {e}")

    except Exception as e:
        raise RuntimeError(f"Grok API error: {e}")
    
    
    
# parse_query("WHO ARE YOU?")