"""Mom Just Learned to Text: one line, written to entry.txt."""

import os

TEXT = (
    "Don't tell your sister you're my favorite. WAIT WHY DID SHE REPLY. "
    "HOW DO I UNSEND. SHE'S TYPING. Love, Mom"
)


def main():
    assert 1 <= len(TEXT) <= 120
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(TEXT + "\n")


if __name__ == "__main__":
    main()
