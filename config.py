import os
from dotenv import load_dotenv

load_dotenv()

# Database Configuration
DB_CONFIG = {
    "dbname": os.getenv("DB_NAME", "your_db"),
    "user": os.getenv("DB_USER", "your_user"),
    "password": os.getenv("DB_PASSWORD", "your_password"),
    "host": os.getenv("DB_HOST", "localhost"),
    "port": os.getenv("DB_PORT", "5432"),
}

# LLaMA Configuration
LLAMA_MODEL_PATH = os.getenv("LLAMA_MODEL_PATH", "llama-7b.gguf")
MODEL_TYPE = "llama"  # Ensure this is "llama" for the LLaMA project
