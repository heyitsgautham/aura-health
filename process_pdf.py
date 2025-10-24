from pypdf import PdfReader
from pathlib import Path
import re

# Path to your PDF
PDF_PATH = '/path/to/your/74page_medical.pdf'  # Replace with actual path
OUTPUT_DIR = Path('./data')

# Specialty sections based on the overview
SPECIALTIES = [
    ("Neurology", "1. Neurology"),
    ("Orthopedics", "2. Orthopedics"),
    ("Dermatology", "3. Dermatology"),
    ("Endocrinology", "4. Endocrinology"),
    ("General Medicine", "5. General Medicine"),
    ("Emergency Medicine", "6. Emergency Medicine")
]

def extract_text_from_pdf(pdf_path):
    reader = PdfReader(pdf_path)
    text = ""
    for page in reader.pages:
        text += page.extract_text() + "\n"
    return text

def split_text_by_specialties(full_text, specialties):
    sections = {}
    lines = full_text.split('\n')
    current_specialty = None
    current_text = []

    for line in lines:
        # Check if line starts a new specialty
        for specialty, header in specialties:
            if header in line.strip():
                # Save previous section
                if current_specialty:
                    sections[current_specialty] = '\n'.join(current_text).strip()
                current_specialty = specialty
                current_text = [line]  # Include the header
                break
        else:
            if current_specialty:
                current_text.append(line)

    # Save the last section
    if current_specialty:
        sections[current_specialty] = '\n'.join(current_text).strip()

    return sections

def save_sections(sections, output_dir):
    output_dir.mkdir(exist_ok=True)
    for specialty, text in sections.items():
        filename = f"{specialty.lower().replace(' ', '_')}.txt"
        filepath = output_dir / filename
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(text)
        print(f"Saved {filename}")

if __name__ == '__main__':
    full_text = extract_text_from_pdf(PDF_PATH)
    sections = split_text_by_specialties(full_text, SPECIALTIES)
    save_sections(sections, OUTPUT_DIR)