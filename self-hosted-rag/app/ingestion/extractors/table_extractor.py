def extract_table_elements(grouped_elements, doc):
    """
    Extract table elements and their captions
    from the classified Docling document.
    """

    extracted_tables = []

    captions = grouped_elements["captions"]

    for index, item in enumerate(grouped_elements["tables"], start=1):

        table_markdown = item.export_to_markdown(doc)

        if not table_markdown or not table_markdown.strip():
            continue

        table_caption = None

        # Get table child references
        table_child_refs = [child.cref for child in item.children]

        for caption in captions:

            # Check child relationship
            if caption.self_ref in table_child_refs:
                table_caption = caption.text
                break

            # Check parent relationship
            if (item.parent and caption.parent and item.parent.cref == caption.parent.cref):
                table_caption = caption.text
                break

        extracted_tables.append({
            "table_index": index,
            "label": item.label.value,
            "caption": table_caption,
            "content": table_markdown.strip()
        })

    return extracted_tables


