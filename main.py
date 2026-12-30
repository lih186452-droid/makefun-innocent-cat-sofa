import os
from hashlib import sha256
from pathlib import Path

EXPECTED_SHA256 = "b4cc8f5ca092e0ada4d77896173c6ba1e8db6118d628140e3d56514230acc33a"


def main():
    image = (Path(__file__).resolve().parent / "cat.jpg").read_bytes()
    if sha256(image).hexdigest() != EXPECTED_SHA256:
        raise SystemExit("cat.jpg does not match the original artwork")

    output = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output.mkdir(parents=True, exist_ok=True)
    (output / "entry.png").write_bytes(image)


if __name__ == "__main__":
    main()
