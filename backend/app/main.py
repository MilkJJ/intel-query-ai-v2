import logging
import os

from fastapi import FastAPI

from app.config import DATA_DIR, OUTPUTS_DIR, REQUIRED_MODELS
from app.db import init_db
from app.logging_config import setup_logging
from app.preflight import run_preflight
from app.routes.orchestrator import router as orchestrator_router

setup_logging()
logger = logging.getLogger("intel_query_ai.backend")

app = FastAPI(title="Intel Query AI Backend", version="0.1.0")

app.include_router(orchestrator_router)


@app.on_event("startup")
def on_startup() -> None:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    OUTPUTS_DIR.mkdir(parents=True, exist_ok=True)
    init_db()

    preflight_result = run_preflight(REQUIRED_MODELS)
    strict = os.getenv("INTEL_QUERY_AI_STRICT_PREFLIGHT", "0") == "1"
    if strict and not preflight_result["ok"]:
        missing = ", ".join(preflight_result["missing"])
        raise RuntimeError(f"Preflight failed. Missing prerequisites: {missing}")

    logger.info("Backend startup complete")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/preflight")
def preflight() -> dict[str, object]:
    return run_preflight(REQUIRED_MODELS)


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("app.main:app", host="127.0.0.1", port=8000, reload=False)
