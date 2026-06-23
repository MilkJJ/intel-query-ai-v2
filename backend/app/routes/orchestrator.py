import json
import logging
from pathlib import Path

from fastapi import APIRouter
from pydantic import BaseModel

from app.agents.generation import generate_pdf, generate_pptx
from app.agents.ingestion import mock_ingest_video
from app.agents.routing import classify_intent
from app.config import OUTPUTS_DIR
from app.persistence import (
    get_or_create_session,
    save_artifact_metadata,
    save_message,
    save_output,
)


logger = logging.getLogger("intel_query_ai.orchestrator")
router = APIRouter(prefix="/api", tags=["orchestrator"])


class QueryRequest(BaseModel):
    query: str
    active_video: str
    history: list[dict] = []


class QueryResponse(BaseModel):
    answer: str
    route: str
    confidence: float
    needs_clarification: bool
    clarification_options: list[str] = []
    output_files: list[str] = []


@router.post("/query", response_model=QueryResponse)
async def handle_query(req: QueryRequest) -> QueryResponse:
    logger.info(f"Query: {req.query[:60]}... | Video: {req.active_video}")

    session_id = get_or_create_session(req.active_video)
    save_message(session_id, "user", req.query)

    routing = classify_intent(req.query)
    logger.info(
        f"Route: {routing.route} | Confidence: {routing.confidence:.2f} | Clarify: {routing.needs_clarification}"
    )

    answer_parts = []
    output_files = []
    try:
        if routing.route == "transcription":
            transcript, vision = mock_ingest_video(req.active_video)
            answer_parts.append(f"**Transcript:**\n{transcript.text}")
            save_artifact_metadata(
                session_id,
                transcript_path=str(Path(OUTPUTS_DIR) / f"transcript_{session_id}.txt"),
            )

        elif routing.route == "vision":
            transcript, vision = mock_ingest_video(req.active_video)
            objects_str = ", ".join(vision.objects)
            answer_parts.append(f"**Objects detected:** {objects_str}")
            if vision.graphs:
                graphs_str = "\n".join(
                    [f"- {g['type']}: {g['description']}" for g in vision.graphs]
                )
                answer_parts.append(f"\n**Graphs found:**\n{graphs_str}")
            answer_parts.append(f"\n**OCR text:** {vision.ocr_text}")

        elif routing.route == "generation":
            transcript, vision = mock_ingest_video(req.active_video)
            if "pdf" in req.query.lower():
                pdf_path = generate_pdf(
                    session_id,
                    transcript.text,
                    vision.objects,
                    vision.graphs,
                    OUTPUTS_DIR,
                )
                output_files.append(pdf_path)
                answer_parts.append(f"PDF report generated: `{Path(pdf_path).name}`")
                save_output(session_id, "pdf", pdf_path)

            elif any(w in req.query.lower() for w in ["ppt", "powerpoint"]):
                pptx_path = generate_pptx(
                    session_id,
                    transcript.text,
                    vision.objects,
                    vision.graphs,
                    OUTPUTS_DIR,
                )
                output_files.append(pptx_path)
                answer_parts.append(f"PPT presentation generated: `{Path(pptx_path).name}`")
                save_output(session_id, "pptx", pptx_path)

            else:
                transcript, vision = mock_ingest_video(req.active_video)
                pdf_path = generate_pdf(
                    session_id,
                    transcript.text,
                    vision.objects,
                    vision.graphs,
                    OUTPUTS_DIR,
                )
                output_files.append(pdf_path)
                answer_parts.append(f"PDF report generated: `{Path(pdf_path).name}`")
                save_output(session_id, "pdf", pdf_path)

        elif routing.route == "summary":
            transcript, vision = mock_ingest_video(req.active_video)
            summary_text = (
                f"Transcript: {transcript.text[:150]}...\n"
                f"Objects: {', '.join(vision.objects)}\n"
                f"Graphs: {len(vision.graphs)} detected"
            )
            answer_parts.append(f"**Summary:**\n{summary_text}")

            if routing.needs_clarification:
                answer_parts.append(
                    "\n**Would you like me to generate a PDF or PPT report?**"
                )

    except Exception as e:
        logger.exception("Error handling query")
        answer_parts = [f"Error: {str(e)}"]

    full_answer = "\n".join(answer_parts)
    save_message(session_id, "assistant", full_answer, routing.route, routing.confidence)

    return QueryResponse(
        answer=full_answer,
        route=routing.route,
        confidence=routing.confidence,
        needs_clarification=routing.needs_clarification,
        clarification_options=routing.clarification_options,
        output_files=output_files,
    )
