import argparse, csv, json, sys
from pathlib import Path

def main():
    p = argparse.ArgumentParser(description="Convert JSON array of objects to CSV.")
    p.add_argument("file", nargs="?", help="JSON file (or stdin)")
    args = p.parse_args()
    raw = Path(args.file).read_text(encoding="utf-8") if args.file else sys.stdin.read()
    rows = json.loads(raw)
    if not isinstance(rows, list) or not rows:
        raise SystemExit("Expected a non-empty JSON list of objects.")
    fields = list(dict.fromkeys(k for r in rows for k in r.keys()))
    writer = csv.DictWriter(sys.stdout, fieldnames=fields)
    writer.writeheader()
    writer.writerows(rows)

if __name__ == "__main__":
    main()
