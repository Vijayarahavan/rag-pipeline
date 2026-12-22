from rag.ingestion.text_cleaner import clean_text


def process_form_elements(extracted_forms):
    """
    Combine extracted form elements page-wise.
    """

    all_forms = []
    current_page = None

    for element in extracted_forms:

        page_no = element.get("page")
        content = element.get("content", "")

        content = clean_text(content)

        if not content:
            continue

        # Add page separator when page changes
        if page_no != current_page:
            all_forms.append(f"\n--- Page {page_no} ---\n")
            current_page = page_no

        all_forms.append(content)

    complete_forms = "\n\n".join(all_forms)

    return complete_forms