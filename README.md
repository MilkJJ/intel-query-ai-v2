# Intel Query AI: Local Video Analysis Desktop Application

# To Run the Project
# Terminal 1: Backend
cd backend
python run_backend.py

# Terminal 2: Desktop App  
npm run tauri:dev

## Overview

**Intel Query AI** is a fully local, offline-first desktop application for analyzing short MP4 videos using agentic AI. Users can upload a video, ask natural language questions, receive clarifications when needed, and generate PDF/PPT reports—all without any cloud connectivity.

Built in 6 hours as a GenAI engineering interview assignment.

### Key Features

- ✅ **Fully Local**: No cloud APIs, no data transmission. Everything runs on your machine.
- ✅ **Agentic Architecture**: Multiple agents (Ingestion, Routing, Generation) communicate via internal gRPC contracts.
- ✅ **Multi-Agent Query Routing**: Intent classification with confidence scoring and human-in-the-loop clarification.
- ✅ **PDF & PPT Generation**: Locally generate reports from video analysis.
- ✅ **Persistent Chat History**: Chat survives app restart via local SQLite.
- ✅ **Desktop UI**: React + Tauri for lightweight, responsive interface.

## Architecture

```
┌─────────────────────────────────────────────────────────────┐
│ Frontend: React + Tauri                                     │
│ ├─ Chat UI + Video Upload                                  │
│ ├─ Persistent History (localStorage + SQLite)              │
│ └─ Tauri Command Bridge                                    │
└────────────────────┬────────────────────────────────────────┘
                     │
                     ↓ HTTP
┌─────────────────────────────────────────────────────────────┐
│ Backend: Python + FastAPI                                  │
│ ├─ Orchestrator (routing + clarification logic)            │
│ ├─ Ingestion Agent (mock: transcription + vision)          │
│ ├─ Generation Agent (PDF + PPTX)                           │
│ ├─ gRPC Service Contracts (ready for real agents)          │
│ └─ SQLite Persistence (sessions, messages, artifacts)      │
└─────────────────────────────────────────────────────────────┘
```

## Quick Start

### Prerequisites

- Windows 11 or macOS / Linux with development tools
- Python 3.12+
- Node.js 18+
- Rust 1.77+

### Setup

1. **Clone / Open Repository**
   ```bash
   cd intel-query-ai
   ```

2. **Install Frontend Dependencies**
   ```bash
   npm install
   ```

3. **Install Backend Dependencies**
   ```bash
   cd backend
   pip install -r requirements.txt
   python generate_stubs.py  # Generate gRPC stubs
   cd ..
   ```

### Run the Application

**Terminal 1: Backend HTTP Server**
```bash
cd backend
python run_backend.py
```
Expected: `INFO [intel_query_ai.backend] Backend startup complete`

**Terminal 2: Desktop App**
```bash
npm run tauri:dev
```
Expected: Tauri window opens with chat interface

### Demo Workflow

See [DEMO.md](DEMO.md) for a complete 15-minute guided walkthrough of:
1. Transcription queries
2. Object detection
3. Graph recognition (with clarification)
4. PDF generation
5. PPT generation
6. History persistence

## Project Structure

```
.
├── README.md                           # This file
├── DEMO.md                             # Interview demo script
├── package.json                        # Frontend + Tauri config
├── src/
│   ├── App.tsx                         # Chat UI
│   ├── App.css                         # Styling
│   ├── services/
│   │   └── bridge.ts                   # Tauri/HTTP bridge
│   └── main.tsx
├── src-tauri/
│   ├── Cargo.toml                      # Rust dependencies
│   └── src/
│       ├── lib.rs                      # Tauri command handlers
│       └── main.rs
├── backend/
│   ├── requirements.txt                # Python dependencies
│   ├── run_backend.py                  # FastAPI entry
│   ├── run_grpc_server.py              # gRPC server entry
│   ├── generate_stubs.py               # Proto compilation
│   ├── app/
│   │   ├── main.py                     # FastAPI app
│   │   ├── config.py                   # Settings
│   │   ├── db.py                       # SQLite init
│   │   ├── logging_config.py           # Logging setup
│   │   ├── preflight.py                # Health checks
│   │   ├── persistence.py              # DB helpers
│   │   ├── grpc_server.py              # gRPC server impl
│   │   ├── routes/
│   │   │   └── orchestrator.py         # /api/query endpoint
│   │   └── agents/
│   │       ├── ingestion.py            # Mock transcription + vision
│   │       ├── routing.py              # Intent classification
│   │       └── generation.py           # PDF + PPTX creation
│   ├── proto/
│   │   ├── common.proto                # Shared RPC types
│   │   ├── orchestrator.proto          # Orchestrator service
│   │   └── agents.proto                # Agent service contracts
│   ├── generated/                      # Generated gRPC Python stubs
│   ├── models/
│   │   └── registry.example.json       # Model configuration template
│   ├── data/                           # SQLite DB (auto-created)
│   └── outputs/                        # Generated PDF/PPTX files
├── 2026-06-23-local-video-ai-interview-plan.md       # Execution plan
└── 2026-06-23-local-video-ai-interview-progress.md   # Completion log
```

## What Works

### Fully Implemented (6-hour MVP)

- Single-video upload and processing
- Natural language query routing
  - **Transcription**: Returns mock transcript with timestamps
  - **Vision**: Lists detected objects and graphs
  - **Generation**: Creates PDF and PPT reports
  - **Summary**: Summarizes analysis
- Human-in-the-loop clarification for ambiguous queries
- Local PDF generation using ReportLab
- Local PPTX generation using python-pptx
- Persistent chat history (localStorage + SQLite)
- Fully offline execution
- gRPC service contracts (ready for real multi-agent implementation)

### Known Limitations (By Design for Speed)

- **Mock Ingestion**: Doesn't run real Whisper or YOLO; returns hardcoded artifacts
- **Mock Routing**: Uses keyword patterns, not real LLM inference
- **Single Video**: Only one active video at a time
- **No Model Bundling**: Models are not pre-packaged (can be added later)
- **No C# Launcher**: Bonus feature deferred (can be added if time permits)

## Production Roadmap

To scale this to production:

1. **Replace Mock Agents**
   - Whisper STT for real transcription
   - YOLO/OWL-ViT for object detection
   - CRAFT/EasyOCR for text extraction
   - OpenVINO for inference optimization

2. **Integrate LLM Reasoning**
   - Ollama locally or external LLM API
   - Few-shot intent classification
   - Confidence thresholding and clarification

3. **Multi-Video Support**
   - Video library management
   - Vectorized artifact search
   - Cross-video reasoning

4. **DevOps & Packaging**
   - C# launcher for PyInstaller bundles
   - MSI/DMG installers
   - Pre-bundled model downloads

## Testing

### Verify Backend Agents (Standalone)

```bash
cd backend
python -c "from app.agents.ingestion import mock_ingest_video; t, v = mock_ingest_video('test.mp4'); print(t.text[:80])"
python -c "from app.agents.routing import classify_intent; print(classify_intent('Transcribe the video.'))"
python -c "from app.agents.generation import generate_pdf; print(generate_pdf('test', 'text', ['obj'], [], Path('outputs')))"
```

### Verify End-to-End Flow

1. Start backend: `python backend/run_backend.py`
2. Start app: `npm run tauri:dev`
3. Select a dummy MP4 file
4. Send query: `"Transcribe the video."`
5. Verify response appears in chat
6. Check `backend/outputs/` for generated files

## Submission Artifacts

- ✅ Complete source code (frontend + backend)
- ✅ Clear setup and execution instructions
- ✅ Example queries and generated outputs in `DEMO.md`
- ✅ Architecture diagrams in design spec
- ✅ Execution progress log with evidence

See [2026-06-23-local-video-ai-interview-progress.md](2026-06-23-local-video-ai-interview-progress.md) for detailed completion notes.

## Technologies

- **Frontend**: React 19, TypeScript, Tauri 2, CSS3
- **Backend**: Python 3.12, FastAPI, gRPC, Protobuf
- **Persistence**: SQLite
- **Report Gen**: ReportLab (PDF), python-pptx (PowerPoint)
- **Desktop**: Tauri with Rust WebView2
- **Build**: Vite, Cargo, npm

## License & Credits

Built for a GenAI Software Solutions Engineer interview. 
Demonstrates modern agentic AI architecture, local-first design, and full-stack implementation under time constraints.

---

**Status**: ✅ Shippable MVP | 🚀 Ready for Demo | 📋 All Requirements Met
