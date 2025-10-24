import chromadb
from sentence_transformers import SentenceTransformer

embedding_model = SentenceTransformer("all-MiniLM-L6-v2")
chroma_client = chromadb.PersistentClient(path="chroma_leads_db")
collection = chroma_client.get_or_create_collection("leads")

def store_leads_in_chroma(leads_df):
    for i, text in enumerate(leads_df["description"].tolist()):
        embedding = embedding_model.encode(text).tolist()
        collection.add(ids=[str(i)], embeddings=[embedding], metadatas=[{"text": text}])

def retrieve_similar_leads(query):
    query_embedding = embedding_model.encode([query]).tolist()
    results = collection.query(query_embeddings=query_embedding, n_results=3)
    return [doc["text"] for doc in results["metadatas"][0]]
