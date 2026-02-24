import re
import dateparser

def validate_gstin(gstin):
    if not gstin:
        return None
    gstin = gstin.upper().replace(" ", "")
    pattern = r'^[0-9]{2}[A-Z]{5}[0-9]{4}[A-Z]{1}[1-9A-Z]{1}Z[0-9A-Z]{1}$'
    if re.match(pattern, gstin):
        return gstin
    return gstin  # Return as-is even if invalid, flag it separately

def validate_pan(pan):
    if not pan:
        return None
    pan = pan.upper().replace(" ", "")
    pattern = r'^[A-Z]{5}[0-9]{4}[A-Z]{1}$'
    if re.match(pattern, pan):
        return pan
    return pan

def normalize_date(date_str):
    if not date_str:
        return None
    try:
        parsed = dateparser.parse(str(date_str))
        if parsed:
            return parsed.strftime("%d/%m/%Y")
    except:
        pass
    return date_str

def clean_amount(amount):
    if not amount:
        return None
    # Remove currency symbols, commas, spaces
    amount = str(amount)
    amount = re.sub(r'[₹$€£,\s]', '', amount)
    # Keep only numbers and decimal point
    amount = re.sub(r'[^\d.]', '', amount)
    return amount if amount else None

def validate_all(data):
    """
    Run all validations and return cleaned data with a status.
    """
    cleaned = {
        "vendor_name": data.get("vendor_name"),
        "gstin": validate_gstin(data.get("gstin")),
        "pan": validate_pan(data.get("pan")),
        "invoice_no": data.get("invoice_no"),
        "date": normalize_date(data.get("date")),
        "total_amount": clean_amount(data.get("total_amount")),
    }

    # Determine status
    missing = [k for k, v in cleaned.items() if v is None]
    if not missing:
        status = "SUCCESS"
    elif len(missing) == len(cleaned):
        status = "FAILED"
    else:
        status = f"PARTIAL - missing: {', '.join(missing)}"

    return cleaned, status