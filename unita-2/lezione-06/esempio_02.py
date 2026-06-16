from PIL import Image, ImageOps, ImageFilter

def preprocess_for_ocr(image_path):
    """Pre-processing base: scala di grigi, contrasto, denoise."""
    img = Image.open(image_path)
    img = ImageOps.grayscale(img)
    img = ImageOps.autocontrast(img)
    img = img.filter(ImageFilter.MedianFilter(size=3))
    return img
