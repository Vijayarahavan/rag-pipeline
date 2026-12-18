def process_technical_content(extracted_content):
    """
    Combine technical content page-wise while preserving formatting.
    """

    all_content = []
    current_page = None

    for element in extracted_content:

        page_no = element.get("page")
        content = element.get("content", "")

        if not content or not content.strip():
            continue

        # Add page separator when page changes
        if page_no != current_page:
            all_content.append(f"\n--- Page {page_no} ---\n")
            current_page = page_no

        all_content.append(content.strip())

    complete_content = "\n\n".join(all_content)

    return complete_content