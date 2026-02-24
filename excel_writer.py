import openpyxl
from openpyxl.styles import PatternFill, Font, Alignment
import os
from config import OUTPUT_EXCEL, EXCEL_HEADERS

# Color fills
GREEN_FILL = PatternFill(start_color="C6EFCE", end_color="C6EFCE", fill_type="solid")
RED_FILL = PatternFill(start_color="FFC7CE", end_color="FFC7CE", fill_type="solid")
YELLOW_FILL = PatternFill(start_color="FFEB9C", end_color="FFEB9C", fill_type="solid")
HEADER_FILL = PatternFill(start_color="2E4057", end_color="2E4057", fill_type="solid")
HEADER_FONT = Font(color="FFFFFF", bold=True)

def get_or_create_workbook():
    if os.path.exists(OUTPUT_EXCEL):
        wb = openpyxl.load_workbook(OUTPUT_EXCEL)
        ws = wb.active
    else:
        wb = openpyxl.Workbook()
        ws = wb.active
        ws.title = "Invoices"
        # Write headers
        for col, header in enumerate(EXCEL_HEADERS, start=1):
            cell = ws.cell(row=1, column=col, value=header)
            cell.fill = HEADER_FILL
            cell.font = HEADER_FONT
            cell.alignment = Alignment(horizontal="center")
        # Set column widths
        widths = [25, 30, 20, 15, 20, 15, 18, 30]
        for col, width in enumerate(widths, start=1):
            ws.column_dimensions[openpyxl.utils.get_column_letter(col)].width = width
    return wb, ws

def write_invoice_row(file_name, data, status):
    wb, ws = get_or_create_workbook()
    next_row = ws.max_row + 1

    row_data = [
        file_name,
        data.get("vendor_name"),
        data.get("gstin"),
        data.get("pan"),
        data.get("invoice_no"),
        data.get("date"),
        data.get("total_amount"),
        status
    ]

    # Choose row color based on status
    if status == "SUCCESS":
        row_fill = GREEN_FILL
    elif status == "FAILED":
        row_fill = RED_FILL
    else:
        row_fill = YELLOW_FILL

    for col, value in enumerate(row_data, start=1):
        cell = ws.cell(row=next_row, column=col, value=value)
        cell.alignment = Alignment(horizontal="left")
        # Color individual cell red if value is missing
        if value is None:
            cell.fill = RED_FILL
        else:
            cell.fill = row_fill

    wb.save(OUTPUT_EXCEL)