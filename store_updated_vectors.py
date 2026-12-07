import pandas as pd
import chromadb

# Load the newly generated embeddings
df = pd.read_pickle("embedded_chunks_v2.pkl")

# Create a separate ChromaDB database
client = chromadb.PersistentClient(path="./chroma_db_v2")

# Create a new collection
collection = client.get_or_create_collection(
    name="whisper_lectures_v2"
)

# Store chunks in batches
batch_size = 100

for i in range(0, len(df), batch_size):
    batch = df.iloc[i:i + batch_size]

    ids = batch["chunk_id"].astype(str).tolist()
    embeddings = batch["embedding"].tolist()
    documents = batch["text"].tolist()

    metadatas = []

    for _, row in batch.iterrows():
        metadatas.append({
            "title": str(row["title"]),
            "number": int(row["number"]),
            "chunk_index": int(row["chunk_index"]),
            "start": float(row["start"]),
            "end": float(row["end"])
        })

    collection.upsert(
        ids=ids,
        embeddings=embeddings,
        documents=documents,
        metadatas=metadatas
    )

    print(f"Stored {min(i + batch_size, len(df))}/{len(df)} chunks")

print("\nStorage completed!")
print("Total records:", collection.count())