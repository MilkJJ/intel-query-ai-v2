from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
OUTPUTS_DIR = BASE_DIR / "outputs"
DB_PATH = DATA_DIR / "intel_query_ai.db"

REQUIRED_MODELS = {
    "ollama_model": "llama3.1:8b",
    "stt_model": "openai/whisper-small",
    "vision_model": "google/owlvit-base-patch32",
}
