from pypdf import PdfReader
from docx import Document


def load_pdf(file_path):
    """Extract text from PDF files."""
    reader = PdfReader(file_path)

    text = ""

    for page in reader.pages:
        page_text = page.extract_text()

        if page_text:
            text += page_text + "\n"

    return text


def load_docx(file_path):
    """Extract text from DOCX files."""
    document = Document(file_path)

    text = ""

    for paragraph in document.paragraphs:
        text += paragraph.text + "\n"

    return text


def load_txt(file_path):
    """Read text from TXT files."""
    with open(file_path, "r", encoding="utf-8") as file:
        return file.read()


def load_document(file_path):
    """Identify file type and load document content."""

    extension = file_path.suffix.lower()

    if extension == ".pdf":
        return load_pdf(file_path)

    elif extension == ".docx":
        return load_docx(file_path)

    elif extension == ".txt":
        return load_txt(file_path)

    else:
        raise ValueError(f"Unsupported file format: {extension}")






# testing porpose:
# file_path = "data/documents/employee_policy.pdf"
# try:
#     extracted_text = load_document(file_path)
# except ValueError as e:
#     print(e)
# print("Extracted Document Text:")
# print(extracted_text)
