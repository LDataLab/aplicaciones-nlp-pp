from pdfminer.high_level import extract_text
from docx import Document

def extract_pdf(path):
    try:
        return extract_text(path)
    except Exception as e:
        return f"ERROR: {e}"

def extract_docx(path):
    doc = Document(path)
    return "\n".join([p.text for p in doc.paragraphs])

