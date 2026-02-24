import os
import sys
from datetime import datetime
from file_handler import load_file
from ocr_engine import extract_text_from_pages
from extractor import extract_invoice_data
from validator import validate_all
from excel_writer import write_invoice_row
from config import ERROR_LOG

def log_error(file_name, error_msg):
    os.makedirs("logs", exist_ok=True)
    with open(ERROR_LOG, "a") as f:
        f.write(f"[{datetime.now()}] FILE: {file_name} | ERROR: {error_msg}\n")

def process_invoice(file_path):
    file_name = os.path.basename(file_path)
    print(f"\n Processing: {file_name}")

    try:
        # Step 1: Load file into images
        print("   → Loading file...")
        images = load_file(file_path)

        # Step 2: Extract text via OCR
        print("   → Running OCR...")
        raw_text = extract_text_from_pages(images)

        # Step 3: AI extraction
        print("   → Extracting data with AI...")
        extracted_data = extract_invoice_data(raw_text)

        # Step 4: Validate and clean
        print("   → Validating...")
        cleaned_data, status = validate_all(extracted_data)

        # Step 5: Write to Excel
        print("   → Writing to Excel...")
        write_invoice_row(file_name, cleaned_data, status)

        print(f"   ✓ Done — Status: {status}")
        return True

    except Exception as e:
        error_msg = str(e)
        print(f"   ✗ FAILED — {error_msg}")
        log_error(file_name, error_msg)
        write_invoice_row(file_name, {}, "FAILED")
        return False

def main(file_paths):
    os.makedirs("output", exist_ok=True)
    os.makedirs("logs", exist_ok=True)

    print(f"\n{'='*50}")
    print(f"  INVOICE AUTOMATION SYSTEM")
    print(f"  Processing {len(file_paths)} file(s)...")
    print(f"{'='*50}")

    success = 0
    failed = 0

    for file_path in file_paths:
        if not os.path.exists(file_path):
            print(f"\n File not found: {file_path}")
            failed += 1
            continue
        result = process_invoice(file_path)
        if result:
            success += 1
        else:
            failed += 1

    print(f"\n{'='*50}")
    print(f"  COMPLETED")
    print(f"  ✓ Success: {success}")
    print(f"  ✗ Failed:  {failed}")
    print(f"  Output: output/invoices_output.xlsx")
    print(f"{'='*50}\n")

if __name__ == "__main__":
    # Pass file paths as command line arguments
    # Example: python main.py invoice1.pdf invoice2.jpg invoice3.pdf
    if len(sys.argv) < 2:
        print("Usage: python main.py file1.pdf file2.jpg ...")
    else:
        main(sys.argv[1:])