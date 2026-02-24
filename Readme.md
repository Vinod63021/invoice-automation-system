🧾 Invoice Automation System
📂 Project Structure

invoice_automation/
│
├── app.py
├── main.py
├── config.py
├── file_handler.py
├── ocr_engine.py
├── extractor.py
├── validator.py
├── excel_writer.py
├── requirements.txt
├── .env
├── output/
└── logs/

📊 Excel Status Meaning

SUCCESS → All fields extracted correctly
PARTIAL → Some fields missing
FAILED → Extraction failed

Rows are color-coded for easy identification.

🧠 Architecture Highlights

Modular design (each component has a single responsibility)

Layout-independent AI extraction

Robust validation layer

Per-file error handling

Batch processing support

Clean Excel formatting

Easily scalable to database or cloud deployment

🚀 Future Improvements

Store data in PostgreSQL / MySQL

Deploy to AWS / Azure / GCP

Convert into REST API microservice

Add authentication & user roles

Add dashboard analytics

Docker containerization

👨‍💻 Author

Vinod Kumar
Invoice Automation System – AI-Based Document Processing
