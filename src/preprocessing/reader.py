import fitz

def extract_reader_text(pdf_path):
    doc = fitz.open(pdf_path)
    text = []

    for page in doc:
        t = page.get_text()
        if t:
            text.append(t)

    return "\n".join(text)