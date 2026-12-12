
from docling.document_converter import DocumentConverter

def load_document(file_path):
    converter = DocumentConverter()

    result = converter.convert(file_path)

    return result.document
