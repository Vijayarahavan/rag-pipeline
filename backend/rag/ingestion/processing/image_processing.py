def process_image_elements(extracted_images):
    """
    Prepare extracted image information for VLM processing.
    """

    processed_images = []

    for image in extracted_images:

        image_path = image.get("image_path")
        caption = image.get("caption")

        if not image_path:
            continue

        processed_images.append({
            "image_index": image["image_index"],
            "page": image.get("page"),
            "image_path": image_path,
            "caption": caption
        })

    return processed_images