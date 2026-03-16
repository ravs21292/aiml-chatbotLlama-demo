# LLaMA Lead Categorization & Chatbot
This project is part of my backend engineering portfolio. The backend architecture, API design, and implementation were designed and built by me while exploring and learning core backend development concepts.

This project uses **LLaMA 2 (Meta)** to classify leads & provide chatbot responses.

## Features
- Uses **LLaMA 2 (local inference)**  
- Classifies leads into:
   - **HR-Based**
   - **Partner-Based**
   - **Vendor-Based**
   - **Resource Hiring**
- FastAPI-powered API  
- Stores leads in **PostgreSQL**  
- Uses **Retrieval-Augmented Generation (RAG) with ChromaDB**  

---

##  Setup & Installation**
### Install Dependencies**
```sh
pip install -r requirements.txt

## Download .gguf model
    - wget https://huggingface.co/meta-llama/Llama-2-7b/resolve/main/llama-2-7b.gguf

## Move to project directory
    - mv llama-2-7b.gguf models/

## create .env and set the path 
    - LLAMA_MODEL_PATH="models/llama-2-7b.gguf"

## Run the API
    - uvicorn app.categorization:app --reload --host 0.0.0.0 --port 8001


## Docker deployment 
    - docker build -t llama-lead-bot .
    - docker run -d -p 8001:8001 llama-lead-bot
