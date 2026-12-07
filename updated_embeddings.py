
import os
import json
import requests
import pandas as pd

INPUT_FOLDER = "updated_jsons"
OUTPUT_FILE = "embedded_chunks_v2.pkl"

# Generate embeddings using Ollama
def create_embedding(text_list):

    response = requests.post(
        "http://localhost:11434/api/embed",
        json={
            "model": "bge-m3",
            "input": text_list
        },
        timeout=300
    )

    response.raise_for_status()

    return response.json()["embeddings"]


# Read all updated JSON files
json_files = sorted([
    f for f in os.listdir(INPUT_FOLDER)
    if f.endswith(".json")
])

print("Total JSON files:", len(json_files))

all_chunks = []

# Extract chunks from JSON files
for json_file in json_files:

    file_path = os.path.join(INPUT_FOLDER, json_file)

    with open(file_path, "r", encoding="utf-8") as f:
        content = json.load(f)

    print("Reading:", json_file)

    for chunk in content["chunks"]:

        chunk_id = f"{chunk['number']}_{chunk['chunk_index']}"

        all_chunks.append({
            "chunk_id": chunk_id,
            "number": chunk["number"],
            "chunk_index": chunk["chunk_index"],
            "title": chunk["title"],
            "start": chunk["start"],
            "end": chunk["end"],
            "text": chunk["text"]
        })


print("\nTotal chunks:", len(all_chunks))


# Generate embeddings in batches
batch_size = 16

for i in range(0, len(all_chunks), batch_size):

    batch = all_chunks[i:i + batch_size]

    texts = [chunk["text"] for chunk in batch]

    embeddings = create_embedding(texts)

    if len(embeddings) != len(batch):
        raise ValueError("Embedding count does not match chunk count")

    for j, embedding in enumerate(embeddings):
        batch[j]["embedding"] = embedding

    print(f"Embedded {min(i + batch_size, len(all_chunks))}/{len(all_chunks)}")


# Convert to DataFrame
df = pd.DataFrame.from_records(all_chunks)

# Save embeddings
df.to_pickle(OUTPUT_FILE)

print("\nEmbedding generation completed!")
print("Total records:", len(df))
print("Saved file:", os.path.abspath(OUTPUT_FILE))