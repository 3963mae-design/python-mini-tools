import argparse, csv, io, json, sys
from pathlib import Path

def main():
    p = argparse.ArgumentParser(description="Convert CSV to JSON array.")
    p.add_argument("file", nargs="?", help="CSV file (or stdin)")
    p.add_argument("--indent", type=int, default=2)
    args = p.parse_args()
    raw = Path(args.file).read_text(encoding="utf-8") if args.file else sys.stdin.read()
    rows = list(csv.DictReader(io.StringIO(raw)))
    print(json.dumps(rows, indent=args.indent, ensure_ascii=False))

if __name__ == "__main__":
    main()
