import pytesseract

def ocr_image(image, lang="ita+eng"):
    """OCR con Tesseract, italiano + inglese."""
    return pytesseract.image_to_string(image, lang=lang)
