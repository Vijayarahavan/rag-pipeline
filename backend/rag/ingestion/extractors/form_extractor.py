def extract_form_elements(grouped_elements):
    """
    Extract form elements with page information.
    """

    extracted_forms = []

    for index, item in enumerate(grouped_elements["forms"], start=1):

        text = getattr(item, "text", None)

        if not text or not text.strip():
            continue

        # Get page number
        page_no = None

        if item.prov:
            page_no = item.prov[0].page_no

        extracted_forms.append({
            "form_index": index,
            "label": item.label.value,
            "page": page_no,
            "content": text.strip()
        })

    return extracted_forms
