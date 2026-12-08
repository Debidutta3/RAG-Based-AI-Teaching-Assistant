import requests

#Function to use the local LLM (Llama model)
def generate_answer(context, question):

    prompt = f"""
You are an intelligent educational teaching assistant.

Your task is to answer the student's question using
the provided lecture context.

STRICT INSTRUCTIONS:

1. Use the lecture context as your primary source.
2. Answer the exact question asked.
3. Do not confuse a general concept with its
   specialized types or subcategories.
4. If the context explains multiple related concepts,
   distinguish them clearly.
5. Do not combine definitions of different concepts.
6. Do not invent information that is not supported
   by the context.
7. If the context does not contain enough information,
   explicitly say so.
8. Give clear, simple and educational explanations.
9. Avoid unnecessary repetition.

IMPORTANT EXAMPLE:

A binary tree allows each node to have at most
two children.

A full binary tree is a special type in which
each node has either zero or two children.

Do not confuse these two definitions.

LECTURE CONTEXT:
{context}

STUDENT QUESTION:
{question}

YOUR ANSWER:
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

    question = input("Ask your question:")

    answer = generate_answer(context, question)

    print("\nGenerated Answer:\n")
    print(answer)