"""One-Line Memecoin Pitch entry: $ALLENKEY.

Writes one made-up memecoin pitch (one sentence, 101 characters) to
/output/entry.txt and prints it. Deterministic: the same line every run.

Gate (RULES.txt): the entry file must be UTF-8 text of 1 to 160 characters,
not only white space. This module enforces that gate itself before writing,
so a bad line can never reach the file.
"""

ENTRY = (
    "$ALLENKEY is the first coin that builds your portfolio "
    "with one tiny tool and three screws left over."
)

MIN_CHARS = 1
MAX_CHARS = 160
OUTPUT_PATH = "/output/entry.txt"


def validate_entry(text: str) -> str:
    """Enforce the sealed gate: 1-160 chars, non-blank, exactly one sentence."""
    if not isinstance(text, str):
        raise TypeError("entry must be str")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} chars, gate requires "
            f"{MIN_CHARS}-{MAX_CHARS}"
        )
    if text.strip().count(".") != 1 or not text.strip().endswith("."):
        raise ValueError("entry must be exactly one sentence")
    return text


def write_entry(text: str, path: str = OUTPUT_PATH) -> str:
    """Validate the line, then write it verbatim and return it."""
    line = validate_entry(text)
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    return line


def main() -> None:
    print(write_entry(ENTRY))


if __name__ == "__main__":
    main()
