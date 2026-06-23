from concurrent import futures
import logging
from pathlib import Path
import sys

import grpc

GENERATED_DIR = Path(__file__).resolve().parent.parent / "generated"
if str(GENERATED_DIR) not in sys.path:
    sys.path.insert(0, str(GENERATED_DIR))

import common_pb2
import orchestrator_pb2
import orchestrator_pb2_grpc


logger = logging.getLogger("intel_query_ai.grpc")


class OrchestratorService(orchestrator_pb2_grpc.OrchestratorServiceServicer):
    def Ping(self, request, context):  # noqa: N802
        message = request.message or "pong"
        return common_pb2.PingResponse(message=f"pong:{message}")

    def HandleQuery(self, request, context):  # noqa: N802
        return orchestrator_pb2.UserQueryResponse(
            answer="Orchestrator skeleton active.",
            route="uninitialized",
            confidence=0.0,
            needs_clarification=False,
            clarification_options=[],
        )


def serve_grpc(host: str = "127.0.0.1", port: int = 50051) -> grpc.Server:
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=4))
    orchestrator_pb2_grpc.add_OrchestratorServiceServicer_to_server(
        OrchestratorService(), server
    )
    address = f"{host}:{port}"
    server.add_insecure_port(address)
    server.start()
    logger.info("gRPC server listening on %s", address)
    return server
