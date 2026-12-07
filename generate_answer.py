#this file generates answers from llama model
import requests

import requests

def generate_answer(context, question):

    prompt = f"""
    You are a helpful educational assistant.

    Answer the user's question using ONLY the
    information provided in the context.

    If the answer is not available in the context,
    say that you don't have enough information.

    Context:
    {context}

    Question:
    {question}

    Answer:
    """

    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "llama3.1:8b",
            "prompt": prompt,
            "stream": False
        },
        timeout=300
    )

    response.raise_for_status()

    return response.json()["response"]

#temporary main function
if __name__ == "__main__":

    context = """
    A binary tree is a tree in which every node
    has at most two children.
    """

    question = "What is a binary tree?"

    answer = generate_answer(context, question)

    print("\nGenerated Answer:\n")
    print(answer)