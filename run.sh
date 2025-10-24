#!/bin/bash
export LLAMA_MODEL_PATH="your_llama_model.gguf"

# Start FastAPI server
uvicorn app.categorization:app --reload --host 0.0.0.0 --port 8001
