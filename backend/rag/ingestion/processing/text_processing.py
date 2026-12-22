from rag.ingestion.text_cleaner import clean_text


def process_text_elements(extracted_text):

    all_text = []
    current_page = None

    for element in extracted_text:

        page_no = element.get("page")
        text = element.get("text", "")

        text = clean_text(text)

        if not text:
            continue

        if page_no != current_page:
            all_text.append(f"\n--- Page {page_no} ---\n")
            current_page = page_no

        all_text.append(text)

    return "\n\n".join(all_text)