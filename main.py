import os

EXCUSE = "Sorry I'm late — the reindeer unionized, the sleigh got a parking ticket, and your chimney has a 'no solicitors' sign."


def deliver():
    assert 0 < len(EXCUSE) <= 140, len(EXCUSE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(EXCUSE)
    print(EXCUSE)


if __name__ == "__main__":
    deliver()
