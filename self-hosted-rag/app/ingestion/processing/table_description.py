import ollama
import os
from dotenv import load_dotenv
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parents[3]

load_dotenv(BASE_DIR / ".env")

MODEL_NAME = os.getenv("LLM_MODEL")


def generate_table_description(processed_tables):
    """
    Generate natural-language descriptions for extracted tables.
    """

    table_descriptions = []

    for table in processed_tables:

        table_index = table["table_index"]
        table_input = table["table_input"]

        prompt = f"""
                    You are a helpful company document assistant.

                    Analyze the provided table and generate a clear description.

                    Explain:
                    1. What the table is about.
                    2. What information its columns contain.
                    3. Important values and relationships.

                    Use only the information available in the table.
                    Do not invent or assume any information.

                    Table:
                    {table_input}

                    Table Description:
                    """

        response = ollama.generate(
            model=MODEL_NAME,
            prompt=prompt,
            stream=False
        )

        description = response["response"].strip()

        table_descriptions.append({
            "table_index": table_index,
            "description": description
        })

    # Combine table index and descriptions into a single text
    complete_table_descriptions = "\n\n".join(f"Table {item['table_index']}:\n{item['description']}"for item in table_descriptions)

    return complete_table_descriptions