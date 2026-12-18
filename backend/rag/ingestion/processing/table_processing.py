def process_table_elements(extracted_tables):
    """
    Prepare table Markdown and captions for LLM processing.
    """

    processed_tables = []

    for table in extracted_tables:

        table_index = table.get("table_index")
        page = table.get("page")
        caption = table.get("caption")
        content = table.get("content", "")

        if not content or not content.strip():
            continue

        # Combine caption and Markdown table
        table_input = ""

        if page:
            table_input += f"Page Number: {page}\n\n"

        if caption:
            table_input += f"Caption: {caption}\n\n"

        table_input += content.strip()

        processed_tables.append({
            "table_index": table_index,
            "page": page,
            "table_input": table_input
        })

    return processed_tables