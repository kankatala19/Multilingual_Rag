from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()


client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)

def generate_answer(query, context):

    prompt = f"""
    You are a helpful AI assistant.

    Answer ONLY the user's question using the provided context.

    Do NOT explain unrelated topics.
    Keep the answer concise and relevant.

    Context:
    {context}

    Question:
    {query}
    """

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0
    )

    return response.choices[0].message.content