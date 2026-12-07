
from pathlib import Path
import pymupdf

print("Starting PDF extraction...")

project_folder = Path(__file__).resolve().parent.parent


pdf_files = [
    project_folder / "papers" / "pair_a" / "paper_a1_2026.pdf",
    project_folder / "papers" / "pair_a" / "paper_a2_2023.pdf",
    project_folder / "papers" / "pair_b" / "paper_b1_2019.pdf",
    project_folder / "papers" / "pair_b" / "paper_b2_2019.pdf",
    project_folder / "papers" / "pair_c" / "paper_c1_2020.pdf",
    project_folder / "papers" / "pair_c" / "paper_c2_2022.pdf"
]


output_folder = project_folder / "outputs"
output_folder.mkdir(exist_ok=True)

for pdf_path in pdf_files:
    print(f"\nReading: {pdf_path.name}")

    if not pdf_path.exists():
        print("ERROR: PDF file not found!")
        continue

    document = pymupdf.open(pdf_path)
    full_text = ""

    for page in document:
        full_text += page.get_text() + "\n"

    output_path = output_folder / (pdf_path.stem + ".txt")
    output_path.write_text(full_text, encoding="utf-8")

    print("Pages:", len(document))
    print("Characters extracted:", len(full_text))
    print("Saved:", output_path)

    document.close()

print("\nPDF extraction completed!")
