from app.ingestion.extractors.text_extractor import extract_text_elements
from app.ingestion.processing.text_processing import process_text_elements

from app.ingestion.extractors.form_extractor import extract_form_elements
from app.ingestion.processing.form_processing import process_form_elements

from app.ingestion.extractors.table_extractor import extract_table_elements
from app.ingestion.processing.table_processing import process_table_elements
from app.ingestion.processing.table_description import generate_table_description

from app.ingestion.extractors.image_extractor import extract_image_elements
from app.ingestion.processing.image_processing import process_image_elements
from app.ingestion.processing.image_description import generate_image_description

from app.ingestion.extractors.technical_content_extractor import extract_technical_content
from app.ingestion.processing.technical_content_processing import process_technical_content


def process_document(doc, grouped_elements):

    extracted_data = {}

    # Extract text
    extracted_data["text"] = extract_text_elements(grouped_elements)

    # Combine text from all pages
    extracted_data["complete_text"] = process_text_elements(extracted_data["text"])



    # Extract tables
    extracted_data["tables"] = extract_table_elements(grouped_elements, doc)

    # Process tables (Markdown + Caption)
    extracted_data["processed_tables"] = process_table_elements(extracted_data["tables"])

    # Generate table descriptions using LLM
    extracted_data["table_descriptions"] = generate_table_description(extracted_data["processed_tables"])



    # Extract forms
    extracted_data["forms"] = extract_form_elements(grouped_elements)

    # Process forms page-wise
    extracted_data["complete_forms"] = process_form_elements(extracted_data["forms"])



    # Extract images and save them
    extracted_data["images"] = extract_image_elements(grouped_elements, doc)

    # Prepare images for VLM
    extracted_data["processed_images"] = process_image_elements(extracted_data["images"])

    # Generate image descriptions using local VLM
    extracted_data["image_descriptions"] = generate_image_description(extracted_data["processed_images"])


    
    # Extract technical content
    extracted_data["technical_content"] = extract_technical_content(grouped_elements)

    # Process technical content page-wise
    extracted_data["complete_technical_content"] = process_technical_content(extracted_data["technical_content"])

    return extracted_data