import os
from pathlib import Path

def main():
    here = Path(__file__).resolve().parent
    raw = (here / "entry-line.txt").read_text(encoding="utf-8")
    line = next(part.strip() for part in raw.splitlines() if part.strip())
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "./output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line, encoding="utf-8")
    print(line)

if __name__ == "__main__":
    main()
