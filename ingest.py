from pathlib import Path

PDF_FOLDER = "documents"

def ingest_documents():
    pdfs = list(Path(PDF_FOLDER).glob("*.pdf"))

    print(f"Found {len(pdfs)} PDF files")

    for pdf in pdfs:
        print(f"Processing: {pdf.name}")

    print("Document ingestion completed")

if __name__ == "__main__":
    ingest_documents()