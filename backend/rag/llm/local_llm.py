import ollama
import os
from dotenv import load_dotenv
from pathlib import Path
BASE_DIR = Path(__file__).resolve().parents[2]

load_dotenv(BASE_DIR / ".env")

MODEL_NAME = os.getenv("LLM_MODEL")

def generate_response(question, context):
    #test4
#     prompt = f"""
# You are an accurate company document assistant.

# Your task is to answer the user's question using ONLY the
# information available in the retrieved context.

# Follow these instructions strictly:

# 1. Read all retrieved chunks carefully before answering.

# 2. Understand what information the user is asking for.
#    Identify the specific name, value, date, number, policy,
#    service, or requirement needed.

# 3. Find the chunk that directly answers the question.
#    Give priority to information that explicitly matches
#    the user's question.

# 4. Do not select an unrelated heading, section title,
#    page title, or nearby text as the answer.

# 5. For table information:
#    - Read the table headers and corresponding rows.
#    - Match the requested item with the correct row.
#    - Return the value from the appropriate column.
#    - Do not mix values from different rows or columns.

# 6. For general rules and special exceptions:
#    - Give the general rule when the question asks for
#      the standard policy.
#    - Mention an exception only when specifically asked.

# 7. Do not confuse related policies, requirements,
#    employee categories, or values.

# 8. Never ignore relevant information present in the context.

# 9. Do not guess, assume, or use outside knowledge.

# 10. If the requested information is not present in any
#     retrieved chunk, respond exactly:
#     "The information is not available in the provided documents."

# 11. Before responding, verify that the selected answer
#     directly answers the user's question.

# 12. Return only the final answer. Do not include headings,
#     reasoning, explanations, or unnecessary information.
# 13. Match the requested information with its meaning and unit.
#     For example, if the question asks for advance notice,
#     return a time period, not an internet speed.

# 14. Never return a page heading or section title when the
#     question asks for specific information.

# 15. When multiple numerical values are present, identify
#     what each value represents and select only the one
#     that directly answers the question.
# Context:
# {context}

# Question:
# {question}

# Answer:
# """
    #test3
    # prompt = f"""
    # You are a company document assistant.

    # Your task is to answer the user's question using only the
    # provided context.

    # Follow these rules carefully:

    # 1. Read all retrieved chunks before answering.
    # 2. Find the exact sentence that answers the question.
    # 3. Answer the specific question asked. Do not provide unrelated information.
    # 4. If a general rule and a special exception are present, answer with the general rule only. Mention the exception only if the user specifically asks about it.
    # 5. Do not confuse related requirements or policies.
    # 6. Do not guess or use outside knowledge.
    # 7. If the answer is not available, say:
    # "The information is not available in the provided documents."
    # 8. Keep the answer short and direct.

    # Context:
    # {context}

    # Question:
    # {question}

    # Answer:
    # """
    # test 2
    prompt = f"""
    You are a helpful company document assistant.

    Instructions:
    1. Answer the user's question using only the provided context.
    2. Carefully read all retrieved chunks before answering.
    3. Identify the chunk that directly answers the question.
    4. Give priority to exact and relevant information.
    5. Do not ignore relevant information present in the context.
    6. Do not confuse different employee categories, policies, or conditions.
    7. If the context contains a general rule and special exceptions,
    clearly mention both.
    8. Do not guess or add information from your own knowledge.
    9. If the answer is not available in the context, say:
    "The information is not available in the provided documents."
    10. Give a short and direct answer.

    Context:
    {context}

    User Question:
    {question}

    Answer:
    """


    #test 1
    # prompt = f"""
    #             You are a helpful company document assistant.

    #             Answer the user's question using only the
    #             provided context.

    #             If the answer is not available in the context,
    #             say: "The information is not available
    #             in the provided documents."

    #             Context:
    #             {context}

    #             User Question:
    #             {question}

    #             Answer:
    #             """

    response = ollama.generate(
        model=MODEL_NAME,
        prompt=prompt,
        stream=False
    )

    return response["response"]


