"""One line: the Wi-Fi router finally confesses.

The program writes a single deadpan confession to /output/entry.txt,
the file the judge reads. The joke is a specific household grudge:
the router does not fail at random, it refuses to compete with the
microwave's nightly ritual in the middle of movie night.
"""

import os

CONFESSION = (
    "I die during your movie every night because at 11:47 the microwave "
    "starts its little sun ritual, and I refuse to compete with a second star."
)


def output_path():
    """Return where the entry text belongs.

    The harness reads /output/entry.txt. When that directory cannot
    be created (a plain local run), fall back to ./output/entry.txt
    so the program still produces its line for a human to inspect.
    """
    try:
        os.makedirs("/output", exist_ok=True)
        return "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        return os.path.join("output", "entry.txt")


def main():
    line = CONFESSION.strip()
    assert 1 <= len(line) <= 280, "the confession must fit one line"
    assert "\n" not in line, "one line means one line"
    path = output_path()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
