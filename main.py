from pathlib import Path

LINE = "Copy every API from the installed code, not memory, and call it done only after the failing case passes and its nearest neighbor still does."

def main():
    assert 0 < len(LINE) < 200
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
