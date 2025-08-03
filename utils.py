import os
import pytesseract
from PIL import Image
from PyPDF2 import PdfReader

def extract_text_pdf(pdf_path):
    text = ""
    with open(pdf_path, "rb") as f:
        reader = PdfReader(f)
        for page in reader.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text
    return text

def extract_text_image(img_path):
    img = Image.open(img_path)
    text = pytesseract.image_to_string(img)
    return text

def extract_text_txt(txt_path):
    with open(txt_path, "r", encoding="utf-8") as f:
        return f.read()

def extract_document_text(path):
    ext = os.path.splitext(path)[-1].lower()
    if ext in [".pdf"]:
        return extract_text_pdf(path)
    elif ext in [".jpg", ".jpeg", ".png"]:
        return extract_text_image(path)
    elif ext in [".txt"]:
        return extract_text_txt(path)
    else:
        raise ValueError("Unsupported file type: " + ext)
