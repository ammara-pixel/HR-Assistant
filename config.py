from pathlib import Path

STORE = Path(__file__).parent / "vector_store"
EMBED_MODEL = "sentence-transformers/all-MiniLM-L6-v2"
LLM_MODEL = "openai/gpt-oss-120b"
TOP_K = 4
NOT_FOUND = "I couldn't find this in the HR documents."
