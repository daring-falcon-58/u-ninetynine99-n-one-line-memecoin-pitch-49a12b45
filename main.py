"""One-Line Memecoin Pitch entry: $ALLENKEY.

Writes one made-up memecoin pitch (one sentence, 101 characters) to
/output/entry.txt and prints it. Deterministic: the same line every run.
"""

ENTRY = (
    "$ALLENKEY is the first coin that builds your portfolio "
    "with one tiny tool and three screws left over."
)


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
