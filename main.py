import os

# The memecoin pitch: an invented coin, pitched straight-faced.
# $NAP pays you to do nothing, which is the whole joke.
# Hold it and sleep on it are the same instruction twice.
# The chart rested too gives the coin a personality.
# No real coin is promoted; the name and line are the entry.
# One sentence, under the 160 character gate.

LINE = (
    "$NAP is the first memecoin that pays you to do nothing: hold it, "
    "sleep on it, and wake up to find the chart rested too."
)


def entry_text():
    return LINE


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(entry_text() + "\n")
    except OSError:
        pass
    print(entry_text())


if __name__ == "__main__":
    main()
