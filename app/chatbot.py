from fastapi import FastAPI
from app.embeddings import retrieve_similar_leads
from app.database import fetch_unclassified_leads
from llama_cpp import Llama
from config import LLAMA_MODEL_PATH

app = FastAPI()
llm = Llama(model_path=LLAMA_MODEL_PATH, n_ctx=1024, n_batch=256, verbose=False)

@app.get("/chat")
def chat(query: str):
    retrieved_leads = retrieve_similar_leads(query)

    prompt = f"""
    You are an AI chatbot helping users understand business leads.

    Based on the retrieved leads:
    {retrieved_leads}

    User Question: {query}
    Provide a helpful response.
    """

    response = llm(prompt, max_tokens=100, temperature=0.5, top_p=0.5)
    return {"response": response["choices"][0]["text"]}
