# 2026-06-23 Local Video AI Interview MVP Plan

## Scope
Build a fully local desktop MVP in one repository: React + Tauri frontend, Python backend, internal gRPC service contracts, SQLite persistence, one active video flow, human-in-the-loop clarification, and local PDF/PPT generation.

## Phase 1: Foundation and Contracts
Goal: runnable desktop shell + backend skeleton + contracts + DB bootstrap.

1. Initialize Tauri shell in current workspace.
2. Create Python backend service skeleton and orchestrator entrypoint.
3. Define protobuf contracts for orchestrator/internal services and generate Python stubs.
4. Add SQLite bootstrap and schema.
5. Add offline preflight checks for local model/runtime readiness.

Milestone: desktop + backend + gRPC contract + DB initialization work end-to-end.

## Phase 2: Ingestion and Extraction
Goal: process one MP4 into transcript and vision artifacts.

1. Implement single-video selection in UI.
2. Build ingestion pipeline (audio extraction + frame sampling).
3. Add transcription agent.
4. Add vision agent (objects/OCR/graph cues).
5. Persist artifacts and processing status.

Milestone: one MP4 processed locally into queryable artifacts.

## Phase 3: Agentic Query and Clarification
Goal: natural-language routing with clarification for ambiguity.

1. Implement intent routing and route map.
2. Integrate local LLM runtime for summarization/reasoning.
3. Implement low-confidence clarification path.
4. Implement chat persistence and reload from SQLite.
5. Wire UI chat to Tauri bridge and backend orchestration.

Milestone: sample query types succeed with persistent history.

## Phase 4: Report Generation and Integration
Goal: generate PDF and PPT from artifacts and conversation.

1. Implement PDF generation agent.
2. Implement PPT generation agent.
3. Surface output files in chat UI.
4. Validate assignment sample prompts end-to-end offline.

Milestone: upload, query, clarification, PDF, PPT all work.

## Phase 5: Hardening and Demo Prep
Goal: deterministic interview demo and submission docs.

1. Add offline guardrails and diagnostics.
2. Prepare deterministic demo script.
3. Finalize setup/run/troubleshooting docs.
4. Add submission summary: works/limitations/challenges/next steps.
5. Optional C# launcher only if core scope is complete.

Milestone: interview-ready, reproducible, offline demo.
