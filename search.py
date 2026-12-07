import chromadb
import requests

#import the generate answer function
from generate_answer import generate_answer

# Connect to existing ChromaDB

# THIS WAS THE PREVIOUS FILES THAT WERE STORED IN THE CHROMADB AND WE WERE RETRIEVING FILES FROM THEM
# client = chromadb.PersistentClient(path="./chroma_db")

# collection = client.get_collection(
#     name="whisper_lectures"
# )

# THIS IS THE NEW FUNCTION TO REFER TO THE CHROMA DB V2 WHERE THE UPDATED FILES ARE PRESENT
client = chromadb.PersistentClient(path="./chroma_db_v2")

collection = client.get_or_create_collection(
    name="whisper_lectures_v2"
)

# Generate embedding for user query
def create_embedding(text):

    response = requests.post(
        "http://localhost:11434/api/embed",
        json={
            "model": "bge-m3",
            "input": text
        },
        timeout=300
    )
    response.raise_for_status()

    return response.json()["embeddings"][0]


# Search relevant chunks
def search_chunks(query):

    query_embedding = create_embedding(query)

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=5
    )

    documents = results["documents"][0]
    # Combine retrieved chunks into one context
    context = "\n\n".join(documents)

    return context


# Main RAG pipeline
if __name__ == "__main__":

    user_query = input("Ask a question: ")

    context = search_chunks(user_query)

    print("\nGenerating answer...\n")

    answer = generate_answer(context, user_query)

    print("Final Answer:\n")
    print(answer)