import pytesseract

def extract_text(image_path):
    text = pytesseract.image_to_string(image_path)
    return text
