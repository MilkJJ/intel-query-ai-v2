from pathlib import Path
from grpc_tools import protoc


ROOT = Path(__file__).resolve().parent
PROTO_DIR = ROOT / "proto"
OUT_DIR = ROOT / "generated"


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    proto_files = [str(p) for p in PROTO_DIR.glob("*.proto")]

    for proto_file in proto_files:
        result = protoc.main(
            [
                "grpc_tools.protoc",
                f"-I{PROTO_DIR}",
                f"--python_out={OUT_DIR}",
                f"--grpc_python_out={OUT_DIR}",
                proto_file,
            ]
        )
        if result != 0:
            raise RuntimeError(f"Failed generating stubs for {proto_file}")

    init_file = OUT_DIR / "__init__.py"
    if not init_file.exists():
        init_file.write_text("", encoding="utf-8")


if __name__ == "__main__":
    main()
