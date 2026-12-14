
RAG_LABEL_GROUPS = {
    "text": {
        "title", "section_header", "text", "paragraph",
        "list_item", "footnote", "reference", "document_index",
        "page_header", "page_footer", "marker"
    },

    "tables": {
        "table"
    },

    "forms": {
        "form", "key_value_region", "grading_scale",
        "empty_value", "field_region", "field_heading",
        "field_item", "field_key", "field_value", "field_hint",
        "checkbox_selected", "checkbox_unselected"
    },

    "images": {
        "picture", "chart"
    },

    "technical_content": {
        "formula", "code", "handwritten_text"
    }
}


def classify_document_elements(doc):
    grouped_elements = {
        category: [] for category in RAG_LABEL_GROUPS
    }

    captions = []

    for item, level in doc.iterate_items():
        label = item.label.value

        if label == "caption":
            captions.append(item)
            continue

        for category, labels in RAG_LABEL_GROUPS.items():
            if label in labels:
                grouped_elements[category].append(item)
                break

    grouped_elements["captions"] = captions

    return grouped_elements


