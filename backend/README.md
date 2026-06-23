# Backend (Phase 1 Skeleton)

## Run

1. Install dependencies:

```bash
C:/Users/A/AppData/Local/Programs/Python/Python312/python.exe -m pip install -r requirements.txt
```

2. Generate gRPC stubs:

```bash
C:/Users/A/AppData/Local/Programs/Python/Python312/python.exe generate_stubs.py
```

3. Start HTTP backend:

```bash
C:/Users/A/AppData/Local/Programs/Python/Python312/python.exe run_backend.py
```

4. Start gRPC server:

```bash
C:/Users/A/AppData/Local/Programs/Python/Python312/python.exe run_grpc_server.py
```

5. Verify gRPC ping:

```bash
C:/Users/A/AppData/Local/Programs/Python/Python312/python.exe ping_grpc.py
```

## Preflight

- Copy `models/registry.example.json` to `models/registry.json`.
- Populate with your local model inventory before demo day.
- `GET /preflight` reports missing local prerequisites.
- Set `INTEL_QUERY_AI_STRICT_PREFLIGHT=1` to fail startup when checks fail.
