"""Write the fridge's 2 AM excuse to /output/entry.txt."""

import hashlib
import os

LINE = "I protected your snacks emotionally; physically, I open when pulled."
EXPECTED_BYTES = 68
EXPECTED_SHA256 = "8bcbf85f79e88bfdf772dec39c4a1c79111267df507c456b71e08d77206d2b91"


def main() -> None:
    assert 1 <= len(LINE) <= 100
    assert len(LINE.split()) <= 15
    data = LINE.encode("utf-8")
    assert len(data) == EXPECTED_BYTES, len(data)
    assert hashlib.sha256(data).hexdigest() == EXPECTED_SHA256
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as f:
        f.write(data)


if __name__ == "__main__":
    main()
