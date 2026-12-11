
import pymupdf
import tabula
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[2]

# Extract text
def extract_text(document):

    extracted_text = []

    for page_number, page in enumerate(document, start=1):

        page_text = page.get_text("text", sort=True)

        if page_text.strip():
            extracted_text.append({
                "page": page_number,
                "text": page_text
            })

    return extracted_text


# Extract embedded images
def extract_embedded_images(document):

    embedded_images_folder = (BASE_DIR / "data" / "processed" / "embedded_images")
    embedded_images_folder.mkdir(parents=True, exist_ok=True)

    extracted_images = []

    for page_number, page in enumerate(document, start=1):

        image_list = page.get_images(full=True)

        for image_index, image_info in enumerate(image_list, start=1):

            xref = image_info[0]
            image_data = document.extract_image(xref)

            image_bytes = image_data["image"]
            image_extension = image_data["ext"]

            image_path = (embedded_images_folder /f"page_{page_number}_image_{image_index}.{image_extension}")

            with open(image_path, "wb") as image_file:
                image_file.write(image_bytes)

            extracted_images.append({
                "page": page_number,
                "embedded_image_path": str(image_path)
            })

    return extracted_images


# Extract vector images (current page-rendering approach)
def extract_vector_images(document):

    vector_images_folder = (BASE_DIR / "data" / "processed" / "vector_images")
    vector_images_folder.mkdir(parents=True, exist_ok=True)

    extracted_images = []

    for page_number, page in enumerate(document, start=1):

        drawings = page.get_drawings()

        if drawings:
            print(f"Vector drawings found on page {page_number}")

            # Render the entire page (not isolated vector diagrams)
            pix = page.get_pixmap(dpi=200)

            vector_image_path = (vector_images_folder /f"page_{page_number}.png")

            pix.save(str(vector_image_path))

            extracted_images.append({
                "page": page_number,
                "vector_image_path": str(vector_image_path)
            })

    return extracted_images


# Extract tables
def extract_tables(file_path):

    extracted_tables = []

    try:
        tables = tabula.read_pdf(
            str(file_path),
            pages="all",
            multiple_tables=True
        )

        for table_index, dataframe in enumerate(tables, start=1):

            if not dataframe.empty:

                table_data = ([dataframe.columns.tolist()]+ dataframe.fillna("").values.tolist())
                table_text = "\n".join(" | ".join(map(str, row))for row in table_data)
                extracted_tables.append({
                    "table_index": table_index,
                    "data": table_text
                })

    except Exception as error:
        print(f"Table extraction failed: {error}")

    return extracted_tables


# Main PDF loader
def load_pdf(file_path):

    file_path = Path(file_path)

    with pymupdf.open(file_path) as document:

        print(f"Processing PDF: {file_path.name}")

        extracted_text = extract_text(document)

        embedded_images = extract_embedded_images(document)

        vector_images = extract_vector_images(document)

        extracted_tables = extract_tables(file_path)

    return {
        "text": extracted_text,
        "embedded_images": embedded_images,
        "vector_images": vector_images,
        "tables": extracted_tables
    }


# Execute PDF loader
result = load_pdf(
    r"C:\Users\Admin\Documents\GitHub\rag-pipeline\self-hosted-rag\data\documents\RAG_PDF_Loader_Test_Document_(20_Pages)-ABC_Technologies_Pvt_Ltd.pdf"
)

print("--------------------------------------")
print("Text:", result["text"])

print("--------------------------------------")
print("Embedded Images:", result["embedded_images"])

print("--------------------------------------")
print("Vector Images:", result["vector_images"])

print("--------------------------------------")
print("Tables:", result["tables"])
