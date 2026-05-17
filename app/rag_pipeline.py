from .embeddings import get_embedding
from .vectordb import search
from .llm import generate_answer

def ask(query):

    # Convert query into embedding
    query_embedding = get_embedding(query)

    # Search similar chunks
    results = search(query_embedding)

    # Extract retrieved documents
    docs = results["documents"][0]

    # Combine chunks into context
    context = "\n".join(docs)

    # Generate final answer
    answer = generate_answer(query, context)

    return answer