import os
import pytesseract
from PIL import Image
from PyPDF2 import PdfReader
from pdf2image import convert_from_path


def extract_text_pdf(pdf_path):
    text = ""
    try:
        # Try extracting digital text first
        reader = PdfReader(open(pdf_path, "rb"))
        for page in reader.pages:
            page_text = page.extract_text()
            if page_text and page_text.strip():
                text += page_text
        if text.strip():
            return text  # Success: digital text found
    except Exception:
        pass  # proceed to OCR fallback

    # Fallback: If no text found, use OCR on images
    print(f"OCR: No embedded text found in {pdf_path}. Running OCR on images...")
    images = convert_from_path(pdf_path)
    for image in images:
        ocr_text = pytesseract.image_to_string(image)
        text += ocr_text + "\n"
    return text

'''def extract_text_pdf(pdf_path):
    text = ""
    with open(pdf_path, "rb") as f:
        reader = PdfReader(f)
        for page in reader.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text
    return text
'''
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
