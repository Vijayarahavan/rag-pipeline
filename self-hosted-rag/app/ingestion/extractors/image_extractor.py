from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[3]
def extract_image_elements(grouped_elements, doc):

    extracted_images = []

    captions = grouped_elements["captions"]

    # Image output folder
    image_folder = BASE_DIR/"data"/"processed"/"extracted_images"
    image_folder.mkdir(parents=True, exist_ok=True)

    for index, item in enumerate(grouped_elements["images"], start=1):

        image_data = item.get_image(doc)

        if image_data is None:
            continue

        image_path = image_folder / f"image_{index}.png"

        # Save image
        image_data.save(image_path, format="PNG")

        image_caption = None

        image_child_refs = [
            child.cref for child in item.children
        ]

        for caption in captions:

            if caption.self_ref in image_child_refs:
                image_caption = caption.text
                break

            if (
                item.parent
                and caption.parent
                and item.parent.cref == caption.parent.cref
            ):
                image_caption = caption.text
                break

        page_no = None

        if item.prov:
            page_no = item.prov[0].page_no

        extracted_images.append({
            "image_index": index,
            "label": item.label.value,
            "page": page_no,
            "self_ref": item.self_ref,
            "caption": image_caption,
            "image_path": str(image_path)
        })

    return extracted_images