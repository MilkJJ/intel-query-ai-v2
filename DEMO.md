# Intel Query AI: Interview Demo Walkthrough

## Prerequisites
Ensure the following are completed before demo day:

1. Install Python 3.12 and backend dependencies:
   ```bash
   cd backend
   pip install -r requirements.txt
   ```

2. Pre-pull required models (optional but recommended):
   ```bash
   ollama pull llama3.1:8b
   ```

3. Generate gRPC stubs:
   ```bash
   python generate_stubs.py
   ```

## Demo Workflow (15-20 minutes)

### 1. Start the backend (Terminal 1)
```bash
cd backend
python run_backend.py
```
Expected: HTTP server running on http://127.0.0.1:8000
Verify: `curl http://127.0.0.1:8000/health`

### 2. Start the gRPC server (Terminal 2, optional for full architecture demo)
```bash
cd backend
python run_grpc_server.py
```
Expected: gRPC server listening on 127.0.0.1:50051

### 3. Launch the desktop app (Terminal 3)
```bash
npm run tauri:dev
```
Expected: Tauri window opens with chat interface

### 4. Run demo queries (in the desktop app UI)

**Query 1: Transcription**
- Click **"Transcribe the video."** (quick prompt)
- Expected: Backend returns mock transcript with timestamps
- Check: Message appears in chat, local storage persists

**Query 2: Object Detection**
- Click **"What objects are shown in the video?"**
- Expected: List of detected objects
- Check: Confident routing (>0.85), no clarification needed

**Query 3: Graph Detection (triggers clarification)**
- Click **"Are there any graphs in the video? If yes, describe them."**
- Expected: Clarification prompt appears with options
- This demonstrates human-in-the-loop capability

**Query 4: PDF Generation**
- Click **"Summarize our discussion so far and generate a PDF."**
- Expected:
  - Backend generates a PDF file
  - File path returned in chat
  - PDF is created locally in `backend/outputs/`
  - Verify file is readable (open it manually)

**Query 5: PPT Generation**
- Click **"Create a PowerPoint with the key points discussed in the video."**
- Expected:
  - Backend generates a PPTX file
  - File path returned in chat
  - PPTX is created locally in `backend/outputs/`
  - Verify file opens in PowerPoint

### 5. Verify Persistence
- Close the desktop app
- Reopen: `npm run tauri:dev`
- Expected: Previous chat history is restored from localStorage

### 6. Verify Offline Mode
- Disconnect from internet (or set firewall rule)
- Run another query
- Expected: Still works without cloud calls

## Key Talking Points During Demo

1. **Full Local Stack**
   - React + Tauri for lightweight desktop UI
   - Python backend with FastAPI orchestrator
   - Internal gRPC contracts between services
   - SQLite for persistent chat history
   - No cloud API calls whatsoever

2. **Architecture Highlights**
   - Ingestion Agent: extracts frames and audio signals
   - Routing Agent: classifies intent with confidence scoring
   - Clarification Engine: asks for disambiguation when needed
   - Generation Agents: creates PDF and PPT artifacts

3. **What Works in 6-hour MVP**
   - Single-video processing end-to-end
   - All 5 sample query types from assignment
   - Human-in-the-loop clarification
   - Persistent chat history
   - PDF and PPT generation
   - Offline-first architecture

4. **What's Placeholder (Due to Time)**
   - Mock ingestion (no real model inference)
   - Mock routing confidence scores (pattern-based, not LLM)
   - Mock graph detection (keywords + structure heuristics)

5. **Path to Production (Future Work)**
   - Replace mock ingestion with real Whisper + YOLO + CRAFT
   - Integrate Ollama for actual LLM routing
   - Add OpenVINO optimizations for inference
   - Implement C# launcher for PyInstaller bundles

## Troubleshooting

**Backend won't start**
- Check Python version: `python --version` (should be 3.12+)
- Reinstall dependencies: `pip install -r requirements.txt`
- Verify port 8000 is not in use: `netstat -tuln | grep 8000`

**Tauri dev won't launch**
- Ensure Rust is installed: `rustc --version`
- Clear cache: `rm -rf .tauri`
- Rebuild: `npm run tauri:dev`

**No PDF/PPT files generated**
- Check `backend/outputs/` directory exists
- Verify `reportlab` and `python-pptx` are installed
- Check backend logs for errors

**Chat history not persisting**
- Verify browser dev tools -> Application -> Local Storage
- Check that localStorage key is set: `intel-query-ai-chat-history`

## Files to Show Interviewer

1. `2026-06-23-local-video-ai-interview-plan.md` — execution plan
2. `2026-06-23-local-video-ai-interview-progress.md` — completion evidence
3. `backend/proto/*.proto` — gRPC contracts  
4. `backend/app/agents/*.py` — agent modules
5. `src/App.tsx` — React chat UI
6. `src-tauri/src/lib.rs` — Tauri command bridge
7. Generated PDF/PPT in `backend/outputs/` — proof of offline generation
