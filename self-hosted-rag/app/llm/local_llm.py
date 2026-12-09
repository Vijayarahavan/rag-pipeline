import ollama
import os
from dotenv import load_dotenv
from pathlib import Path
BASE_DIR = Path(__file__).resolve().parents[1]

load_dotenv(BASE_DIR / ".env")

MODEL_NAME = os.getenv("LLM_MODEL")

def generate_response(question, context):

    prompt = f"""
                You are a helpful company document assistant.

                Answer the user's question using only the
                provided context.

                If the answer is not available in the context,
                say: "The information is not available
                in the provided documents."

                Context:
                {context}

                User Question:
                {question}

                Answer:
                """

    response = ollama.generate(
        model=MODEL_NAME,
        prompt=prompt,
        stream=False
    )

    return response["response"]


