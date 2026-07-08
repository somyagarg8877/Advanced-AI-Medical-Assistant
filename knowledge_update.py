import chromadb
from sentence_transformers import SentenceTransformer
from pypdf import PdfReader

model = SentenceTransformer("all-MiniLM-L6-v2")

client = chromadb.PersistentClient(path="vectorstore")
collection = client.get_collection("medical")

def add_pdf(pdf_path):

    reader = PdfReader(pdf_path)

    text = ""

    for page in reader.pages:
        t = page.extract_text()

        if t:
            text += t

    chunks = text.split("\n")

    for i, chunk in enumerate(chunks):

        if len(chunk) > 20:

            embedding = model.encode(chunk).tolist()

            collection.add(
                ids=[f"pdf_{i}"],
                embeddings=[embedding],
                documents=[chunk],
                metadatas=[{"source":"pdf"}]
            )

    return "PDF Added Successfully"