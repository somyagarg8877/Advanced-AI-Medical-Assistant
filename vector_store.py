import chromadb
from sentence_transformers import SentenceTransformer
from medical_data_loader import medical_data

# Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Create ChromaDB client
client = chromadb.PersistentClient(path="vectorstore")

# Create collection
collection = client.get_or_create_collection("medical")

print("Creating embeddings...")

for i, item in enumerate(medical_data):

    embedding = model.encode(item["question"]).tolist()

    collection.add(
        ids=[str(i)],
        embeddings=[embedding],
        documents=[item["answer"]],
        metadatas=[{"question": item["question"]}]
    )

print("✅ Vector Database Created Successfully!")