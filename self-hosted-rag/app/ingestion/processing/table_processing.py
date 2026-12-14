def process_table_elements(extracted_tables):
    """
    Prepare table Markdown and captions for LLM processing.
    """

    processed_tables = []

    for table in extracted_tables:

        table_index = table.get("table_index")
        caption = table.get("caption")
        content = table.get("content", "")

        if not content or not content.strip():
            continue

        # Combine caption and Markdown table
        table_input = ""

        if caption:
            table_input += f"Caption: {caption}\n\n"

        table_input += content.strip()

        processed_tables.append({
            "table_index": table_index,
            "table_input": table_input
        })

    return processed_tables