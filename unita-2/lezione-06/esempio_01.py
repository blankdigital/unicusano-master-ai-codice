def detect_pdf_type(pdf_path):
    """Restituisce 'text' se il PDF ha testo estraibile, altrimenti 'scan'."""
    import PyPDF2
    with open(pdf_path, "rb") as f:
        reader = PyPDF2.PdfReader(f)
        text = "".join((p.extract_text() or "") for p in reader.pages)
    return "text" if len(text.strip()) > 100 else "scan"
