import os
from dotenv import load_dotenv

load_dotenv()

# API Key
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# Tesseract path - change this to where YOU installed Tesseract
TESSERACT_PATH = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

# Poppler path - change this to where YOU extracted Poppler
POPPLER_PATH = r"C:\poppler-25.12.0\Library\bin"

# Output paths
OUTPUT_EXCEL = "output/invoices_output.xlsx"
ERROR_LOG = "logs/error_log.txt"

# Excel column headers
EXCEL_HEADERS = [
    "File Name",
    "Vendor Name",
    "GSTIN No",
    "PAN No",
    "Invoice No",
    "Date",
    "Total Amount",
    "Status"
]