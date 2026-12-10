import os
import pymupdf
import tabula
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[2]

def load_pdf(file_path):
    """Extract text, images, and tables from PDF files."""

    file_path = Path(file_path)

    # Output folder for extracted images
    image_folder = os.path.join(BASE_DIR,"data/processed/images")
    image_folder.mkdir(parents=True, exist_ok=True)

    extracted_text = []
    extracted_tables = []
    extracted_images = []

    # Open PDF using PyMuPDF
    with pymupdf.open(file_path) as document:

        for page_number, page in enumerate(document, start=1):

            print(f"Processing page {page_number}...")

            # Extract text using PyMuPDF
            page_text = page.get_text("text", sort=True)

            if page_text.strip():
                extracted_text.append({
                    "page": page_number,
                    "text": page_text
                })

            # Extract images using PyMuPDF
            image_list = page.get_images(full=True)

            for image_index, image_info in enumerate(image_list, start=1):

                xref = image_info[0]
                image_data = document.extract_image(xref)

                image_bytes = image_data["image"]
                image_extension = image_data["ext"]

                image_path = (
                    image_folder /
                    f"page_{page_number}_image_{image_index}.{image_extension}"
                )

                with open(image_path, "wb") as image_file:
                    image_file.write(image_bytes)

                extracted_images.append({
                    "page": page_number,
                    "image_path": str(image_path)
                })

    # Extract tables using Tabula
    try:
        tables = tabula.read_pdf(
            str(file_path),
            pages="all",
            multiple_tables=True
        )

        for table_index, dataframe in enumerate(tables, start=1):

            if not dataframe.empty:

                # table_data = dataframe.fillna("").values.tolist()
                table_data = [dataframe.columns.tolist()] + dataframe.fillna("").values.tolist()
                extracted_tables.append({
                    "table_index": table_index,
                    "data": table_data
                })

    except Exception as error:
        print(f"Table extraction failed: {error}")

    return {
        "text": extracted_text,
        "tables": extracted_tables,
        "images": extracted_images
    }
