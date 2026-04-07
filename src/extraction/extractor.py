import json
import re
from src.core.openai_client import call_llm
from .prompt import build_extraction_prompt


def safe_parse_json(text):
    try:
        return json.loads(text)
    except:
        match = re.search(r'\{.*\}', text, re.DOTALL)
        if match:
            try:
                return json.loads(match.group())
            except:
                return {}
        return {}


def extract_fir_data(reader_text, ocr_text):

    prompt = build_extraction_prompt(reader_text, ocr_text)
    print(prompt)

    response = call_llm(prompt)

    return safe_parse_json(response)