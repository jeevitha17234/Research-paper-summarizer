from pathlib import Path

EMBED_MODEL_NAME = "all-MiniLM-L6-v2"
CHUNK_WORDS = 200

CACHE_DIR = Path("./cache")
CACHE_DIR.mkdir(exist_ok=True)

DEFAULT_SECTIONS = ["Introduction", "Objective", "Dataset", "Methodology", "Results", "Conclusion"]
