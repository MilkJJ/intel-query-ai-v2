from pathlib import Path
import sys

import grpc

GENERATED_DIR = Path(__file__).resolve().parent / "generated"
if str(GENERATED_DIR) not in sys.path:
    sys.path.insert(0, str(GENERATED_DIR))

import common_pb2
import orchestrator_pb2_grpc


def main() -> None:
    with grpc.insecure_channel("127.0.0.1:50051") as channel:
        stub = orchestrator_pb2_grpc.OrchestratorServiceStub(channel)
        resp = stub.Ping(common_pb2.PingRequest(message="hello"), timeout=5)
        print(resp.message)


if __name__ == "__main__":
    main()
