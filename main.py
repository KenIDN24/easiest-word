import os

OUT = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
WORD = "Defenestration"

assert 1 <= len(WORD) <= 280
assert len(WORD.split()) == 1


def main():
    os.makedirs(OUT, exist_ok=True)
    path = os.path.join(OUT, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(WORD + "\n")


if __name__ == "__main__":
    main()
