import os
import pandas as pd
from concurrent.futures import ProcessPoolExecutor

from main import run_pipeline   # 👈 your existing function


DATA_DIR = "data"


def process_pdf(pdf_path):
    try:
        result = run_pipeline(pdf_path)
        result["file_name"] = os.path.basename(pdf_path)
        return result
    except Exception as e:
        return {
            "file_name": os.path.basename(pdf_path),
            "error": str(e)
        }


def main():
    pdfs = [
        os.path.join(DATA_DIR, f)
        for f in os.listdir(DATA_DIR)
        if f.endswith(".pdf")
    ]

    results = []

    with ProcessPoolExecutor(max_workers=8) as executor:
        for res in executor.map(process_pdf, pdfs):
            results.append(res)

    df = pd.DataFrame(results)
    df.to_excel("output.xlsx", index=False)


if __name__ == "__main__":
    main()