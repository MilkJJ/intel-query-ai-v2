from pathlib import Path
from shutil import which

from app.config import BASE_DIR


MODEL_REGISTRY_FILE = BASE_DIR / "models" / "registry.json"


def run_preflight(required_models: dict[str, str]) -> dict[str, object]:
    checks: dict[str, bool] = {
        "ffmpeg_available": which("ffmpeg") is not None,
        "ollama_available": which("ollama") is not None,
        "model_registry_present": Path(MODEL_REGISTRY_FILE).exists(),
    }

    missing = [name for name, ok in checks.items() if not ok]

    return {
        "ok": len(missing) == 0,
        "checks": checks,
        "required_models": required_models,
        "missing": missing,
        "hint": "Create backend/models/registry.json and pre-pull models before demo day.",
    }
