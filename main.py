"""Write the one-line pitch for the bounty-winning agent to entry.txt.

Winning line from the 12-candidate tournament in NOTES.md: names the
agent and make.fun, states input and output, lands a repeatable turn.
"""
import os

ENTRY = "Feed your make.fun agent a bounty, wake up to winning code. It never sleeps, so you can."


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, "the entry must fit the 140-char gate"
    assert ENTRY.strip(), "the entry must not be only white space"
    assert "\n" not in ENTRY, "the entry is a single line"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
