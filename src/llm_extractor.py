# src/llm_extractor.py

import google.generativeai as genai
import json
import os
from dotenv import load_dotenv

# ---------------------------------------------
# Load API Key
# ---------------------------------------------
load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

MODEL_NAME = "gemini-flash-latest"


# ---------------------------------------------
# LLM Extraction
# ---------------------------------------------
def extract_claims_with_llm(email_body, sender_email):

    if not email_body or len(email_body.strip()) == 0:
        print("No body detected")
        return {"claims": []}

    model = genai.GenerativeModel(MODEL_NAME)

    prompt = f"""
You are an information extraction system.

Extract structured claims from the email below.

Allowed claim types:
- DECISION
- COMMITMENT
- FACT
- REQUEST
- OTHER

Rules:
- Output STRICT JSON only
- No explanations
- No markdown
- evidence_span must be exact text from email
- confidence must be between 0 and 1

Return EXACTLY this format:

{{
  "claims": [
    {{
      "type": "DECISION | COMMITMENT | FACT | REQUEST | OTHER",
      "subject": "{sender_email}",
      "object": "short structured meaning",
      "evidence_span": "exact text from email",
      "confidence": 0.0
    }}
  ]
}}

Email:
\"\"\"{email_body}\"\"\"
"""

    try:
        response = model.generate_content(prompt)

        if not hasattr(response, "text") or response.text is None:
            print("Gemini returned no text.")
            return {"claims": []}

        raw_text = response.text.strip()

        # Remove markdown fences if Gemini adds them
        if raw_text.startswith("```"):
            raw_text = raw_text.replace("```json", "")
            raw_text = raw_text.replace("```", "").strip()

        parsed_json = json.loads(raw_text)

        # Basic sanity check
        if "claims" not in parsed_json:
            print("No 'claims' key in response.")
            return {"claims": []}

        # ---------------------------------------------
        # Normalize Subject (IMPORTANT FIX)
        # ---------------------------------------------
        claims = parsed_json.get("claims", [])

        for claim in claims:
            claim["subject"] = sender_email

        return {"claims": claims}

    except json.JSONDecodeError as je:
        print("JSON PARSE ERROR:", je)
        print("RAW TEXT WAS:")
        print(raw_text)
        return {"claims": []}

    except Exception as e:
        print("LLM ERROR:", e)
        return {"claims": []}