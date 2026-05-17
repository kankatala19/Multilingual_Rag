from .rag_pipeline import ask

print("===== Multilingual RAG Chatbot =====")

while True:

    query = input("\nAsk your question: ")

    # Exit condition
    if query.lower() == "exit":
        print("Goodbye!")
        break

    response = ask(query)

    print("\nAI Response:\n")
    print(response)