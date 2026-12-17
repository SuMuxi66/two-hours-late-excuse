"""Two hours late, one perfect excuse."""
from pathlib import Path

LINE = "Sorry I'm late — my neighbor's wedding ran long and I was the ring bearer. I don't know them, but I committed."


def main():
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")
    out.chmod(0o644)


if __name__ == "__main__":
    main()
