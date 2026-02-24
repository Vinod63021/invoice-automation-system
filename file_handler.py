import fitz  # PyMuPDF
from pdf2image import convert_from_path
from PIL import Image
import os
from config import POPPLER_PATH

def load_file(file_path):
    """
    Accepts a file path.
    Returns a list of PIL Image objects (one per page).
    Supports: PDF, JPG, PNG, TIFF, BMP
    """
    images = []
    extension = os.path.splitext(file_path)[1].lower()

    if extension == ".pdf":
        try:
            # Convert each PDF page to an image
            pages = convert_from_path(
                file_path,
                dpi=300,  # Higher DPI = better OCR accuracy
                poppler_path=POPPLER_PATH
            )
            images.extend(pages)
        except Exception as e:
            raise Exception(f"Failed to read PDF: {e}")

    elif extension in [".jpg", ".jpeg", ".png", ".tiff", ".tif", ".bmp"]:
        try:
            img = Image.open(file_path)
            images.append(img)
        except Exception as e:
            raise Exception(f"Failed to read image: {e}")

    else:
        raise Exception(f"Unsupported file format: {extension}")

    return images