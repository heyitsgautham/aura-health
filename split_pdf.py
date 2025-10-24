#!/usr/bin/env python3
"""
PDF Splitter for Medical Knowledge Base
Splits a large PDF into specialty-specific text files
"""

import sys
from pathlib import Path
from pypdf import PdfReader
import re

def extract_specialty_content(pdf_path: str, output_dir: str = "./data"):
    """
    Extract content by specialty from the medical PDF
    """
    output_path = Path(output_dir)
    output_path.mkdir(exist_ok=True)

    reader = PdfReader(pdf_path)
    total_pages = len(reader.pages)

    print(f"Processing {total_pages} pages from {pdf_path}")

    # Specialty patterns to identify sections
    specialties = {
        'neurology': re.compile(r'neurology|brain.*nervous|stroke|epilepsy|parkinson', re.IGNORECASE),
        'orthopedics': re.compile(r'orthopedic|bone.*joint|osteoarthritis|rheumatoid|fracture|osteoporosis', re.IGNORECASE),
        'dermatology': re.compile(r'dermatology|skin.*condition|acne|eczema|psoriasis', re.IGNORECASE),
        'endocrinology': re.compile(r'endocrinology|diabetes.*hormone|thyroid|insulin', re.IGNORECASE),
        'general_medicine': re.compile(r'general.*medicine|hypertension|coronary.*disease', re.IGNORECASE),
        'emergency_medicine': re.compile(r'emergency.*medicine|trauma|atls|acls|sepsis', re.IGNORECASE)
    }

    # Content storage
    specialty_content = {spec: [] for spec in specialties.keys()}

    current_specialty = None
    page_buffer = []

    for page_num, page in enumerate(reader.pages):
        text = page.extract_text()

        # Check for specialty headers
        for spec, pattern in specialties.items():
            if pattern.search(text):
                # Save previous specialty content
                if current_specialty and page_buffer:
                    specialty_content[current_specialty].extend(page_buffer)
                    page_buffer = []

                current_specialty = spec
                print(f"Found {spec} section at page {page_num + 1}")
                break

        # Add page to current specialty
        if current_specialty:
            page_buffer.append(f"\n--- Page {page_num + 1} ---\n{text}")
        else:
            # If no specialty detected, add to general medicine as fallback
            page_buffer.append(f"\n--- Page {page_num + 1} ---\n{text}")

    # Save remaining content
    if current_specialty and page_buffer:
        specialty_content[current_specialty].extend(page_buffer)

    # Write specialty files
    for spec, content in specialty_content.items():
        if content:  # Only create file if there's content
            filename = f"{spec}.txt"
            filepath = output_path / filename

            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(f"# {spec.upper().replace('_', ' ')} MEDICAL KNOWLEDGE BASE\n\n")
                f.write("".join(content))

            print(f"Created {filepath} with {len(content)} pages of content")

    print("PDF splitting complete!")

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python split_pdf.py <path_to_pdf>")
        sys.exit(1)

    pdf_path = sys.argv[1]
    if not Path(pdf_path).exists():
        print(f"Error: PDF file '{pdf_path}' not found")
        sys.exit(1)

    extract_specialty_content(pdf_path)