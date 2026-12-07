import pandas as pd
import chromadb

#Load embeddings
df = pd.read_pickle("embedded_chunks.pkl")

# Create persistent ChromaDB storage
client = chromadb.PersistentClient(path="./chroma_db")

# Create or retrieve collection
collection = client.get_or_create_collection(
    name="whisper_lectures"
)

# Insert chunks into ChromaDB
for _, row in df.iterrows():

    metadata = {}

    for col in ["title", "number", "start", "end"]:
        if col in df.columns and pd.notna(row[col]):
            metadata[col] = row[col].item() if hasattr(row[col], "item") else row[col]

    collection.upsert(
        ids=[str(row["chunk_id"])],
        embeddings=[row["embedding"]],
        documents=[row["text"]],
        metadatas=[metadata]
    )

print("Embeddings stored successfully!")

print("Total chunks:", collection.count())