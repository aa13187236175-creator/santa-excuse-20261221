import os

# Santa, at the door, parcel in hand, explaining himself.
EXCUSE = (
    "Sorry I'm late — the reindeer unionized, the sleigh got a parking "
    "ticket, and your chimney has a 'no solicitors' sign."
)
LIMIT = 140  # gate: 1..140 characters


def deliver():
    """Write Santa's excuse where the judge reads it."""
    assert 0 < len(EXCUSE) <= LIMIT, len(EXCUSE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(EXCUSE)
    print(EXCUSE)


if __name__ == "__main__":
    deliver()
