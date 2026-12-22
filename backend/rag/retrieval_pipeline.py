# from rag.retrieval.hybrid_retriever import hybrid_search
# from rag.llm.local_llm import generate_response


# def run_rag_pipeline():

#     print("\n===================================")
#     print("     SELF-HOSTED RAG CHATBOT")
#     print("===================================")

#     while True:

#         # Step 1: Get user question
#         question = input("\nEnter your question (or type 'exit'): ").strip()

#         if question.lower() == "exit":
#             print("Exiting RAG chatbot...")
#             break

#         if not question.strip():
#             print("Please enter a question.")
#             continue

#         try:
#             # Step 2: Retrieve relevant document chunks
#             print("\nSearching relevant documents...")

#             retrieved_results = hybrid_search(
#                 question,
#                 top_k=5
#             )
            
#             if not retrieved_results:
#                 print("No relevant documents found.")
#                 continue

#             # Step 3: Prepare context
#             context = "\n\n".join(
#                 [
#                     f"Source: {result['source']}\n"
#                     f"Content Type: {result['content_type']}\n"
#                     f"Content: {result['text']}"
#                     for result in retrieved_results
#                 ]
#             )

#             # print("\n========== RETRIEVED CHUNKS ==========\n")

#             # for i, result in enumerate(retrieved_results, start=1):
#             #     print(f"Chunk {i}")
#             #     print(f"Source: {result['source']}")
#             #     print(f"Content Type: {result['content_type']}")
#             #     print(f"Content: {result['text']}")
#             #     print("-" * 80)

#             # print(f"\nTotal Retrieved Chunks: {len(retrieved_results)}")

#             # Step 4: Generate answer using Local LLM
#             print("\nGenerating answer...")

#             answer = generate_response(
#                 question=question,
#                 context=context
#             )

#             # Step 5: Display final answer
#             print("\n===================================")
#             print("             ANSWER")
#             print("===================================")
#             print(answer)

#         except Exception as e:
#             print(f"\nError in RAG pipeline: {e}")


# if __name__ == "__main__":
#     run_rag_pipeline()