# ocr_utils.py

import pytesseract
from PIL import Image

def ocr_image_to_text(image_path):
    """
    Extract text from image using pytesseract OCR.
    """
    try:
        text = pytesseract.image_to_string(Image.open(image_path))
        return text
    except Exception as e:
        return f"Error in OCR: {e}"

def parse_identity_fields(text):
    """
    Dummy parser – split text into lines and return sample fields.
    Replace with real parsing logic.
    """
    lines = text.split("\n")
    return {
        "name": lines[0] if len(lines) > 0 else "",
        "dob": lines[1] if len(lines) > 1 else "",
        "id_number": lines[2] if len(lines) > 2 else ""
    }
