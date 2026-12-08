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
        n_results=10
    )

    #debug
    print("\n--- RETRIEVED CHUNKS ---")

    for i, doc in enumerate(results["documents"][0]):

        distance = results["distances"][0][i]

        print(f"\nResult {i+1}:")
        print(f"Distance: {distance}")
        print(doc)

    documents = results["documents"][0]
    metadatas = results["metadatas"][0]

    # Combine retrieved chunks into one context
    context = "\n\n".join(documents)

    sources = []

    for metadata in metadatas:
        source = {
            "title": metadata["title"],
            "number": metadata["number"],
            "start": metadata["start"],
            "end": metadata["end"]
        }

        sources.append(source)

    return context, sources


# Main RAG pipeline
if __name__ == "__main__":

    user_query = input("Ask a question: ")

    context, sources = search_chunks(user_query)

    print("\nGenerating answer...\n")

    answer = generate_answer(context, user_query)

    print("Final Answer:\n")
    print(answer)

    print("\nSources:\n")

    for source in sources:

        print(f"Lecture: {source['title']}")
        print(f"Lecture Number: {source['number']}")
        print(f"Timestamp: {source['start']:.2f}s - {source['end']:.2f}s")
        print("-" * 40)
