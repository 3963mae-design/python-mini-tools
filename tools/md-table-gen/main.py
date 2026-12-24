import argparse, csv, io, sys
from pathlib import Path

def main():
    p = argparse.ArgumentParser(description="Convert CSV into a Markdown table.")
    p.add_argument("file", nargs="?", help="CSV file (or stdin)")
    args = p.parse_args()
    raw = Path(args.file).read_text(encoding="utf-8") if args.file else sys.stdin.read()
    rows = list(csv.reader(io.StringIO(raw)))
    if not rows:
        return
    header = rows[0]
    print("| " + " | ".join(header) + " |")
    print("| " + " | ".join("---" for _ in header) + " |")
    for r in rows[1:]:
        print("| " + " | ".join(r) + " |")

if __name__ == "__main__":
    main()
