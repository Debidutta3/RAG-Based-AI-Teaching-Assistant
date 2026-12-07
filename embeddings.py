
import requests
import pandas as pd
import os
import json


# Function to create embeddings
def create_embedding(text_list):

    all_embeddings = []

    batch_size = 16

    for i in range(0, len(text_list), batch_size):

        batch = text_list[i:i + batch_size]

        r = requests.post(
            "http://localhost:11434/api/embed",
            json={
                "model": "bge-m3",
                "input": batch
            },
            timeout=300
        )

        r.raise_for_status()

        response = r.json()

        if "embeddings" not in response:
            print(response)
            raise Exception("Embedding generation failed")

        all_embeddings.extend(response["embeddings"])

    return all_embeddings


# Get all JSON files
jsons = os.listdir("jsons")

# Store all chunks
my_dicts = []

# Unique chunk ID
chunk_id = 0


# Process each JSON file
for json_file in jsons:

    with open(f"jsons/{json_file}", encoding="utf-8") as f:
        content = json.load(f)

    print(f"Creating Embeddings for {json_file}")

    # Take text from JSON chunks
    embeddings = create_embedding(
        [c["text"] for c in content["chunks"]]
    )

    for i, chunk in enumerate(content["chunks"]):

        chunk["chunk_id"] = chunk_id
        chunk["embedding"] = embeddings[i]

        chunk_id += 1

        # Add values to chunk list
        my_dicts.append(chunk)


# Convert chunks into DataFrame
df = pd.DataFrame.from_records(my_dicts)

print(df)

# Save embeddings
df.to_pickle("embedded_chunks.pkl")

print("Embeddings generated successfully!")