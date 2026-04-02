import os
from src.preprocessing.reader import extract_reader_text
from src.preprocessing.ocr import run_ocr_on_pdf

from src.extraction.extractor import extract_fir_data
from src.postprocessing.normalizer import normalize_output


def run_pipeline(pdf_path):

    os.makedirs("output", exist_ok=True)

    # ---------- TEXT EXTRACTION ----------
    reader_text = extract_reader_text(pdf_path)
    ocr_text = run_ocr_on_pdf(pdf_path)

    # Debug save
    with open("output/reader_text.txt", "w", encoding="utf-8") as f:
        f.write(reader_text)

    with open("output/ocr_text.txt", "w", encoding="utf-8") as f:
        f.write(ocr_text)

    # ---------- SINGLE LLM CALL ----------
    data = extract_fir_data(reader_text, ocr_text)

    with open("output/raw_llm.json", "w", encoding="utf-8") as f:
        import json
        json.dump(data, f, indent=4, ensure_ascii=False)

    # ---------- NORMALIZE ----------
    data = normalize_output(data)

    with open("output/final.json", "w", encoding="utf-8") as f:
        import json
        json.dump(data, f, indent=4, ensure_ascii=False)

    return data