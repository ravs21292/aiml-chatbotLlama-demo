from fastapi import FastAPI, HTTPException
from llama_cpp import Llama
from app.database import get_db_connection
from config import LLAMA_MODEL_PATH

app = FastAPI()
llama = Llama(model_path=LLAMA_MODEL_PATH, n_ctx=1024, n_batch=256, verbose=False)

def classify_lead_with_llama(lead_description: str) -> str:
    """
    Classify a lead using LLaMA model.
    """
    prompt = f"""
    You are an AI assistant classifying business leads.

    Given the following lead description, classify it into one of these categories:
    - "HR-Based" → If the lead is about job applications, internships, or recruitment.
    - "Partner-Based" → If the lead is about collaboration, partnerships, or joint ventures.
    - "Vendor-Based" → If the lead is looking for software services, agency work, or vendor deals.
    - "Resource Hiring" → If the lead is looking to hire dedicated developers or teams.

    Lead Description:
    "{lead_description}"

    Respond ONLY with the category name (one of "HR-Based", "Partner-Based", "Vendor-Based", or "Resource Hiring").
    """

    response = llama(prompt, max_tokens=10, temperature=0, top_p=0.5)
    return response["choices"][0]["text"].strip()

@app.get("/lead/categorize")
def categorize_lead(lead_id: int):
    conn = get_db_connection()
    cur = conn.cursor()

    cur.execute("SELECT id, description, category FROM leads WHERE id = %s", (lead_id,))
    lead = cur.fetchone()

    if not lead:
        raise HTTPException(status_code=404, detail="Lead not found")

    lead_id, description, category = lead

    if category:
        return {"lead_id": lead_id, "description": description, "category": category, "message": "Lead is already categorized."}

    new_category = classify_lead_with_llama(description)

    cur.execute("UPDATE leads SET category=%s WHERE id=%s", (new_category, lead_id))
    conn.commit()
    cur.close()
    conn.close()

    return {"lead_id": lead_id, "description": description, "category": new_category, "message": "Lead categorized successfully."}
