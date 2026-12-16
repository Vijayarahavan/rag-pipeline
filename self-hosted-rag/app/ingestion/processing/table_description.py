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
        page = table.get("page")
        table_input = table["table_input"]
        print("table_index:",table_index)
        prompt = f"""
                Describe what this table represents.
                Identify its columns and purpose.
                Do not reproduce the rows or values.
                Do not invent information.

                Table:
                {table_input}
                """
        # prompt = f"""
        #         You are a table data extraction assistant.

        #         Analyze the provided table and describe ALL its contents.

        #         Requirements:

        #         1. Explain what the table is about.
        #         2. Include every column name.
        #         3. Include every row and every cell value.
        #         4. Preserve all numbers, names, dates, amounts, units, symbols, and text exactly as shown.
        #         5. Maintain the original row and column order.
        #         6. Do not skip, summarize, shorten, or combine any rows.
        #         7. Do not omit repeated values.
        #         8. Represent empty cells as "Empty".
        #         9. Do not calculate, modify, or assume any values.
        #         10. If the table is large, continue including all remaining rows until the entire table is covered.

        #         The output must contain the complete table data, not just a general description.

        #         Table:
        #         {table_input}

        #         Complete Table Description:
        #         """

        response = ollama.generate(
            model=MODEL_NAME,
            prompt=prompt,
            stream=False
        )

        description = response["response"].strip()

        table_descriptions.append({
            "table_index": table_index,
            "page": page,
            "table_input":table_input ,
            "description": description
        })

    # Combine table index, page number, and descriptions
    complete_table_descriptions = "\n\n".join(
        f"Table {item['table_index']}:\n"
        f"Page Number: {item['page']}\n"
        f"Table Input: {item['table_input']}\n"
        f"Description: {item['description']}"
        for item in table_descriptions
    )

    return complete_table_descriptions