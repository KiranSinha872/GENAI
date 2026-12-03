from pathlib import Path
from pypdf import PdfReader

DEFAULT_PDF = Path(__file__).resolve().parent / "sample pdf" / "Comprehensive Guide to Common Illnesses & Symptom Reference.pdf"

def load_pdf(path):
    reader = PdfReader(path)
    text = ""
    for page in reader.pages:
        text += page.extract_text() or ""
    return text

if __name__ == "__main__":
    text = load_pdf(DEFAULT_PDF)
    print(text[:300])  # Print the first 300 characters of the extracted text