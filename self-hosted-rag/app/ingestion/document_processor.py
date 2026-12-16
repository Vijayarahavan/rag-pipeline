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

from app.ingestion.recursive_chunking import chunk_and_generate_embeddings
from app.embeddings.bge_m3_embedding import generate_embeddings
def process_document(doc, grouped_elements):

    extracted_data = {}

    #                                   Text

    # Text Extraction
    print("\n========== TEXT EXTRACTION ==========")

    extracted_data["text"] = extract_text_elements(grouped_elements)
    print("1. Text elements extracted:", len(extracted_data["text"]))
    print("extracted text")
    print(extracted_data["text"])
    # Text Processing
    print("\n========== TEXT PROCESSING ==========")

    extracted_data["complete_text"] = process_text_elements(
        extracted_data["text"]
    )
    print("2. Complete text length:", len(extracted_data["complete_text"]))

    # Text Chunking
    print("\n========== TEXT CHUNKING ==========")

    complete_text = extracted_data.get("complete_text", "")

    if complete_text and complete_text.strip():

        extracted_data["text_chunks"] = chunk_and_generate_embeddings(
            complete_text
        )
        print("3. Total text chunks:", len(extracted_data["text_chunks"]))

        # Embedding Generation
        print("\n========== EMBEDDING GENERATION ==========")

        dense_embeddings, sparse_embeddings = generate_embeddings(
            extracted_data["text_chunks"]
        )

        extracted_data["text_dense_embeddings"] = dense_embeddings
        extracted_data["text_sparse_embeddings"] = sparse_embeddings

        print("4. Dense embeddings:", len(dense_embeddings))
        print("5. Sparse embeddings:", len(sparse_embeddings))
        print("Text embedding completed")

    else:
        extracted_data["text_chunks"] = []
        extracted_data["text_dense_embeddings"] = []
        extracted_data["text_sparse_embeddings"] = []

        print("No text content found. Skipping text embeddings.")

    #                                   Table
    # Table Extraction
    print("\n========== TABLE EXTRACTION ==========")

    extracted_data["tables"] = extract_table_elements(grouped_elements, doc)
    print("1. Tables extracted:", len(extracted_data["tables"]))


    # Table Processing
    print("\n========== TABLE PROCESSING ==========")

    extracted_data["processed_tables"] = process_table_elements(
        extracted_data["tables"]
    )
    print("2. Tables processed:", len(extracted_data["processed_tables"]))


    # Table Description Generation
    print("\n========== TABLE DESCRIPTION GENERATION ==========")

    extracted_data["table_descriptions"] = generate_table_description(
        extracted_data["processed_tables"]
    )

    print("table_descriptions")
    print(extracted_data["table_descriptions"])
    print("3. Table descriptions generated")


    # Table Chunking
    print("\n========== TABLE CHUNKING ==========")

    table_descriptions = extracted_data.get("table_descriptions", "")

    if table_descriptions and table_descriptions.strip():

        extracted_data["table_chunks"] = chunk_and_generate_embeddings(
            table_descriptions
        )
        print("4. Total table chunks:", len(extracted_data["table_chunks"]))

        # Embedding Generation
        print("\n========== TABLE EMBEDDING GENERATION ==========")

        table_dense_embeddings, table_sparse_embeddings = generate_embeddings(
            extracted_data["table_chunks"]
        )

        extracted_data["table_dense_embeddings"] = table_dense_embeddings
        extracted_data["table_sparse_embeddings"] = table_sparse_embeddings

        print("5. Dense embeddings:", len(table_dense_embeddings))
        print("6. Sparse embeddings:", len(table_sparse_embeddings))
        print("Table embedding completed")

    else:
        extracted_data["table_chunks"] = []
        extracted_data["table_dense_embeddings"] = []
        extracted_data["table_sparse_embeddings"] = []

        print("No table content found. Skipping table embeddings.")
    


    #                                   Forms

    # # Form Extraction
    print("\n========== FORM EXTRACTION ==========")

    extracted_data["forms"] = extract_form_elements(grouped_elements)
    print("1. Forms extracted:", len(extracted_data["forms"]))
    
    # print(extracted_data["forms"])

    # for item, level in doc.iterate_items():

    #     if item.prov and item.prov[0].page_no == 15:
    #         print(
    #             "Label:", item.label.value,
    #             "| Content:", getattr(item, "text", None),
    #             "| Reference:", item.self_ref
    #         )
    # # Form Processing
    print("\n========== FORM PROCESSING ==========")

    extracted_data["complete_forms"] = process_form_elements(extracted_data["forms"])
    print("Complete Form")
    print(extracted_data["complete_forms"])

    print("2. Form content processed")


    # Form Chunking
    print("\n========== FORM CHUNKING ==========")

    complete_forms = extracted_data.get("complete_forms", "")

    if complete_forms and complete_forms.strip():

        extracted_data["form_chunks"] = chunk_and_generate_embeddings(
            complete_forms
        )
        print("3. Total form chunks:", len(extracted_data["form_chunks"]))

        # Embedding Generation
        print("\n========== FORM EMBEDDING GENERATION ==========")

        form_dense, form_sparse = generate_embeddings(
            extracted_data["form_chunks"]
        )

        extracted_data["form_dense_embeddings"] = form_dense
        extracted_data["form_sparse_embeddings"] = form_sparse

        print("4. Dense embeddings:", len(form_dense))
        print("5. Sparse embeddings:", len(form_sparse))
        print("Form embedding completed")

    else:
        extracted_data["form_chunks"] = []
        extracted_data["form_dense_embeddings"] = []
        extracted_data["form_sparse_embeddings"] = []

        print("No form content found. Skipping form embeddings.")
    


    # # #                                   Images
 

    # # Image Extraction
    # print("\n========== IMAGE EXTRACTION ==========")

    # extracted_data["images"] = extract_image_elements(grouped_elements, doc)
    # print("1. Images extracted:", len(extracted_data["images"]))
    

    # # Image Processing
    # print("\n========== IMAGE PROCESSING ==========")

    # extracted_data["processed_images"] = process_image_elements(
    #     extracted_data["images"]
    # )
    # print("2. Images prepared for VLM:", len(extracted_data["processed_images"]))


    # # Image Description Generation
    # print("\n========== IMAGE DESCRIPTION GENERATION ==========")

    # if extracted_data["processed_images"]:
    #     extracted_data["image_descriptions"] = generate_image_description(extracted_data["processed_images"])

    #     print("3. Image descriptions generated")
    #     print("Image_descriptions")
    #     print(extracted_data["image_descriptions"])
    # else:
    #     extracted_data["image_descriptions"] = ""
    #     print("No images available for VLM processing.")


    # # Image Chunking
    # print("\n========== IMAGE CHUNKING ==========")

    # image_descriptions = extracted_data["image_descriptions"]

    # if image_descriptions and image_descriptions.strip():

    #     extracted_data["image_chunks"] = chunk_and_generate_embeddings(
    #         image_descriptions
    #     )
    #     print("4. Total image chunks:", len(extracted_data["image_chunks"]))

    #     # Embedding Generation
    #     print("\n========== IMAGE EMBEDDING GENERATION ==========")

    #     image_dense_embeddings, image_sparse_embeddings = generate_embeddings(
    #         extracted_data["image_chunks"]
    #     )

    #     extracted_data["image_dense_embeddings"] = image_dense_embeddings
    #     extracted_data["image_sparse_embeddings"] = image_sparse_embeddings

    #     print("5. Dense embeddings:", len(image_dense_embeddings))
    #     print("6. Sparse embeddings:", len(image_sparse_embeddings))
    #     print("Image embedding completed")

    # else:
    #     extracted_data["image_chunks"] = []
    #     extracted_data["image_dense_embeddings"] = []
    #     extracted_data["image_sparse_embeddings"] = []

    #     print("No image content found. Skipping image embeddings.")
    

    # #                                   Technical content    
    # # Technical Content Extraction
    print("\n========== TECHNICAL CONTENT EXTRACTION ==========")

    extracted_data["technical_content"] = extract_technical_content(grouped_elements)
    print("1. Technical elements extracted:", len(extracted_data["technical_content"]))
    print("Extracted Technical content")
    print(extracted_data["technical_content"])

    # for item, level in doc.iterate_items():

    #     if item.prov and item.prov[0].page_no == 15:
    #         print(
    #             "Label:", item.label.value,
    #             "| Content:", getattr(item, "text", None),
    #             "| Reference:", item.self_ref
    #         )

    # print("\n========== FORMULA DIAGNOSTICS ==========")

    # for item, level in doc.iterate_items():
    #     if item.label.value == "formula":
    #         print("Formula:", item.text)
    #         print("Page:", item.prov[0].page_no if item.prov else None)
    #         print("--------------------------------")

    # Technical Content Processing
    print("\n========== TECHNICAL CONTENT PROCESSING ==========")

    extracted_data["complete_technical_content"] = process_technical_content(extracted_data["technical_content"])

    print("2. Technical content processed")


    # Technical Content Chunking
    print("\n========== TECHNICAL CONTENT CHUNKING ==========")

    complete_technical_content = extracted_data.get("complete_technical_content", "")

    if complete_technical_content and complete_technical_content.strip():

        extracted_data["technical_content_chunks"] = chunk_and_generate_embeddings(complete_technical_content)
        print("3. Total technical content chunks:",len(extracted_data["technical_content_chunks"]))

        # Embedding Generation
        print("\n========== TECHNICAL CONTENT EMBEDDING GENERATION ==========")

        technical_dense_embeddings, technical_sparse_embeddings = generate_embeddings(
            extracted_data["technical_content_chunks"]
        )

        extracted_data["technical_dense_embeddings"] = technical_dense_embeddings
        extracted_data["technical_sparse_embeddings"] = technical_sparse_embeddings

        print("4. Dense embeddings:", len(technical_dense_embeddings))
        print("5. Sparse embeddings:", len(technical_sparse_embeddings))
        print("Technical content embedding completed")

    else:
        extracted_data["technical_content_chunks"] = []
        extracted_data["technical_dense_embeddings"] = []
        extracted_data["technical_sparse_embeddings"] = []

        print("No technical content found. Skipping technical content embeddings.")

    return extracted_data 