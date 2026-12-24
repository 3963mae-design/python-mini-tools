import argparse, csv, io, sys
from pathlib import Path

def main():
    p = argparse.ArgumentParser(description="Quick summary of a CSV file.")
    p.add_argument("file", nargs="?", help="CSV file (or stdin)")
    args = p.parse_args()
    raw = Path(args.file).read_text(encoding="utf-8") if args.file else sys.stdin.read()
    reader = csv.DictReader(io.StringIO(raw))
    rows = list(reader)
    fields = reader.fieldnames or []
    print(f"Rows: {len(rows)}, Columns: {len(fields)}")
    for f in fields:
        empty = sum(1 for r in rows if not (r.get(f) or "").strip())
        uniq = len({r.get(f, "") for r in rows})
        print(f"  - {f}: {uniq} unique, {empty} empty")

if __name__ == "__main__":
    main()
