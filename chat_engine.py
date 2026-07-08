import chromadb
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")

client = chromadb.PersistentClient(path="vectorstore")
collection = client.get_collection("medical")

def search_answer(question):

    embedding = model.encode(question).tolist()

    result = collection.query(
        query_embeddings=[embedding],
        n_results=1
    )

    answer = result["documents"][0][0]

    if len(answer) > 600:
        answer = answer[:600] + "..."

    return answer