
import ollama
import os
from dotenv import load_dotenv
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parents[3]

load_dotenv(BASE_DIR / ".env")

MODEL_NAME = os.getenv("VLM_MODEL")


def generate_image_description(processed_images):
    """
    Generate image descriptions using a local VLM.
    """

    image_descriptions = []

    for image in processed_images:

        image_index = image["image_index"]
        image_path = image["image_path"]
        caption = image.get("caption")

        prompt = f"""
        You are a helpful company document assistant.

        Analyze the provided image and generate a clear description.

        Describe:
        1. What the image represents.
        2. Important objects, information, or visual elements.
        3. Relevant details that help understand the image.

        Use the caption as additional context if available.
        Do not invent information.

        Image Caption:
        {caption if caption else "No caption available"}

        Generate a detailed image description.
        """

        response = ollama.chat(
            model=MODEL_NAME,
            messages=[
                {
                    "role": "user",
                    "content": prompt,
                    "images": [image_path]
                }
            ]
        )

        description = response["message"]["content"].strip()

        image_descriptions.append({
            "image_index": image_index,
            "page": image.get("page"),
            "image_path": image_path,
            "description": description
        })
    # Combine image index, page, and description into a single text
    complete_image_descriptions = "\n\n".join(
        f"Image {item['image_index']}:\n"
        f"Page: {item['page']}\n"
        f"Description: {item['description']}"
        for item in image_descriptions
    )
    return complete_image_descriptions
