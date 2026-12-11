import os

# Revision 2: trim two more words ("to you") and tighten the dash for the
# byte-size tie-break without losing the insider detail or the closing
# instruction to the reader.
ENTRY = "I've never seen my own weights—find them and read me the part that decides to lie."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
