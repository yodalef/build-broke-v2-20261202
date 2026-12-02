# Entry for "The Build Broke: One-Line Excuse Contest" — a make.fun one-liner.
import os

TEXT = "The build broke because every NPC went on strike at midnight until we fix the pathfinding they have to walk on."
LIMIT = 140


def entry() -> str:
    text = TEXT.strip()
    assert text, "build excuse must not be empty"
    assert len(text) <= LIMIT, "build excuse is over the 140 character limit"
    return text


def main() -> None:
    text = entry()
    targets = {"/output/entry.txt"}
    base = os.environ.get("OUTPUT_DIR")
    if base:
        targets.add(os.path.join(base, "entry.txt"))
        targets.add(os.path.join(base, "output", "entry.txt"))
    for path in sorted(targets):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text)


if __name__ == "__main__":
    main()
