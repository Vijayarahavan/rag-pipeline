def extract_technical_content(grouped_elements):
    """
    Extract technical content with page information.
    """

    extracted_content = []

    for index, item in enumerate(
        grouped_elements["technical_content"], start=1
    ):

        text = getattr(item, "text", None)

        if not text or not text.strip():
            continue

        # Get page number
        page_no = None

        if item.prov:
            page_no = item.prov[0].page_no

        extracted_content.append({
            "content_index": index,
            "label": item.label.value,
            "page": page_no,
            "content": text.strip()
        })

    return extracted_content
