
def extract_text_elements(grouped_elements):
    """
    Extract text elements with page information.
    """

    extracted_text = []

    for item in grouped_elements["text"]:

        text = getattr(item, "text", None)

        if not text or not text.strip():
            continue

        # Get page number
        page_no = None

        if item.prov:
            page_no = item.prov[0].page_no

        extracted_text.append({
            "label": item.label.value,
            "page": page_no,
            "text": text.strip()
        })

    return extracted_text

