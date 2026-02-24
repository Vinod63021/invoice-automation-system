import pytesseract
from PIL import Image, ImageFilter, ImageEnhance
from config import TESSERACT_PATH

# Tell pytesseract where Tesseract is installed
pytesseract.pytesseract.tesseract_cmd = TESSERACT_PATH

def preprocess_image(image):
    """
    Clean up the image before OCR to improve accuracy.
    """
    # Convert to grayscale
    image = image.convert("L")

    # Increase sharpness
    enhancer = ImageEnhance.Sharpness(image)
    image = enhancer.enhance(2.0)

    # Increase contrast
    enhancer = ImageEnhance.Contrast(image)
    image = enhancer.enhance(2.0)

    # Apply slight blur to remove noise
    image = image.filter(ImageFilter.MedianFilter())

    return image

def extract_text_from_image(image):
    """
    Takes a PIL image, preprocesses it, runs OCR, returns raw text string.
    """
    cleaned_image = preprocess_image(image)
    
    # Run Tesseract OCR
    text = pytesseract.image_to_string(
        cleaned_image,
        lang="eng",
        config="--psm 6"  # psm 6 = assume a single uniform block of text
    )
    
    return text

def extract_text_from_pages(images):
    """
    Accepts a list of images (pages), returns combined text from all pages.
    """
    full_text = ""
    for i, image in enumerate(images):
        page_text = extract_text_from_image(image)
        full_text += f"\n--- PAGE {i+1} ---\n{page_text}"
    
    return full_text