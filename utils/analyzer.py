import os
import json
from google import genai
from dotenv import load_dotenv

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

MODEL_NAME = "gemini-2.5-flash"

ANALYSIS_PROMPT = """
You are a misinformation and media literacy expert. Analyze the following text and return ONLY a valid JSON object (no markdown, no extra text) with this exact structure:

{
  "risk_score": <integer 0-100, where 100 = extremely manipulative/likely misinformation>,
  "emotional_manipulation": {
    "score": <integer 0-100>,
    "explanation": "<short explanation>",
    "triggers_found": ["<phrase 1>", "<phrase 2>"]
  },
  "fact_checkability": {
    "score": <integer 0-100, where 100 = very vague/unverifiable claims>,
    "explanation": "<short explanation>",
    "vague_claims": ["<claim 1>", "<claim 2>"]
  },
  "propaganda_techniques": [
    {
      "technique": "<name e.g. Strawman, False Dichotomy, Cherry Picking, Appeal to Fear, Ad Hominem, Bandwagon>",
      "explanation": "<where and how it appears>"
    }
  ],
  "overall_summary": "<2-3 sentence plain-English summary of the analysis>",
  "verdict": "<one of: Low Risk, Moderate Risk, High Risk, Very High Risk>"
}

Text to analyze:
\"\"\"
{TEXT}
\"\"\"
"""

def analyze_text(text: str) -> dict:
    prompt = ANALYSIS_PROMPT.replace("{TEXT}", text)

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt
    )
    raw = response.text.strip()

    if raw.startswith("```"):
        raw = raw.strip("`")
        raw = raw.replace("json", "", 1).strip()

    try:
        result = json.loads(raw)
        return result
    except json.JSONDecodeError:
        return {
            "error": "Could not parse AI response",
            "raw_response": raw
        }


if __name__ == "__main__":
    sample_text = """
    BREAKING: Scientists who don't want you to know the TRUTH are hiding this!
    Studies show that this one simple trick cures everything doctors won't tell you about.
    Big Pharma is covering this up because they don't want to lose billions in profit!
    """
    result = analyze_text(sample_text)
    print(json.dumps(result, indent=2))