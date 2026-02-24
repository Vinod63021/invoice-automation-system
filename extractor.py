import json
import re
from google import genai
from config import GEMINI_API_KEY

# Initialize new Gemini client
client = genai.Client(api_key=GEMINI_API_KEY)


def build_prompt(ocr_text):
    return f"""
You are an expert invoice data extraction AI.

Extract the following fields from the invoice text:

- vendor_name
- gstin (15 character GSTIN)
- pan (10 character PAN)
- invoice_no
- date
- total_amount (number only, no currency symbol)

Return ONLY valid JSON like:

{{
  "vendor_name": "",
  "gstin": "",
  "pan": "",
  "invoice_no": "",
  "date": "",
  "total_amount": ""
}}

If a field is not found, use null.

Invoice Text:
{ocr_text}
"""


def extract_invoice_data(ocr_text):
    prompt = build_prompt(ocr_text)

    try:
        response = client.models.generate_content(
            model="gemini-flash-latest",
            contents=prompt
        )

        raw_response = response.text.strip()

        # Clean markdown wrapping
        raw_response = re.sub(r"```json", "", raw_response)
        raw_response = re.sub(r"```", "", raw_response).strip()

        return json.loads(raw_response)

    except json.JSONDecodeError:
        return {
            "vendor_name": None,
            "gstin": None,
            "pan": None,
            "invoice_no": None,
            "date": None,
            "total_amount": None
        }

    except Exception as e:
        raise Exception(f"Gemini API error: {e}")