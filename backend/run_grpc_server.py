import logging
import time

from app.logging_config import setup_logging
from app.grpc_server import serve_grpc


def main() -> None:
    setup_logging()
    server = serve_grpc()
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        logging.info("Stopping gRPC server")
        server.stop(grace=0)


if __name__ == "__main__":
    main()
