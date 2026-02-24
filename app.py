import streamlit as st
import os
import tempfile
from file_handler import load_file
from ocr_engine import extract_text_from_pages
from extractor import extract_invoice_data
from validator import validate_all
from excel_writer import write_invoice_row
import pandas as pd

st.set_page_config(
    page_title="Invoice Automation System",
    page_icon="🧾",
    layout="wide"
)

st.title("🧾 Invoice Automation System")
st.markdown("Upload invoices in any format — PDF, JPG, PNG. The system will extract and save data automatically.")

uploaded_files = st.file_uploader(
    "Upload Invoice Files",
    type=["pdf", "jpg", "jpeg", "png", "tiff"],
    accept_multiple_files=True
)

if uploaded_files:
    st.info(f"{len(uploaded_files)} file(s) uploaded. Ready to process.")

    if st.button("🚀 Process Invoices", type="primary"):
        results = []
        progress_bar = st.progress(0)
        status_text = st.empty()
        os.makedirs("output", exist_ok=True)
        os.makedirs("logs", exist_ok=True)

        for i, uploaded_file in enumerate(uploaded_files):
            status_text.text(f"Processing: {uploaded_file.name}...")

            # Save uploaded file temporarily
            with tempfile.NamedTemporaryFile(
                delete=False,
                suffix=os.path.splitext(uploaded_file.name)[1]
            ) as tmp:
                tmp.write(uploaded_file.read())
                tmp_path = tmp.name

            try:
                images = load_file(tmp_path)
                raw_text = extract_text_from_pages(images)
                extracted = extract_invoice_data(raw_text)
                cleaned, status = validate_all(extracted)

                write_invoice_row(uploaded_file.name, cleaned, status)

                results.append({
                    "File": uploaded_file.name,
                    "Vendor": cleaned.get("vendor_name", "—"),
                    "GSTIN": cleaned.get("gstin", "—"),
                    "PAN": cleaned.get("pan", "—"),
                    "Invoice No": cleaned.get("invoice_no", "—"),
                    "Date": cleaned.get("date", "—"),
                    "Amount": cleaned.get("total_amount", "—"),
                    "Status": status
                })
            except Exception as e:
                results.append({
                    "File": uploaded_file.name,
                    "Vendor": "ERROR", "GSTIN": "—", "PAN": "—",
                    "Invoice No": "—", "Date": "—", "Amount": "—",
                    "Status": f"FAILED: {str(e)}"
                })
            finally:
                os.unlink(tmp_path)  # Delete temp file

            progress_bar.progress((i + 1) / len(uploaded_files))

        status_text.text("✅ All files processed!")
        st.success("Processing complete!")

        # Show results table
        df = pd.DataFrame(results)
        st.dataframe(df, use_container_width=True)

        # Download button for Excel
        with open("output/invoices_output.xlsx", "rb") as f:
            st.download_button(
                label="📥 Download Excel File",
                data=f,
                file_name="invoices_output.xlsx",
                mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
            )