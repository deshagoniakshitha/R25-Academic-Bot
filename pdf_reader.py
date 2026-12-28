
from pypdf import PdfReader

pdf_path = "R25_Regulations.pdf"

reader = PdfReader(pdf_path)

print("R25 Regulations PDF loaded successfully!")
print("Total pages:", len(reader.pages))

print("\nExtracting PDF content...\n")

for page_number, page in enumerate(reader.pages[:3], start=1):
    text = page.extract_text() or ""
    print(f"\n--- Page {page_number} ---")
    print(text[:1000])
