import argparse, json, sys
from pathlib import Path

def main():
    p = argparse.ArgumentParser(description="Format or minify JSON.")
    p.add_argument("file", nargs="?", help="JSON file (or stdin)")
    p.add_argument("--indent", type=int, default=2)
    p.add_argument("--minify", action="store_true")
    p.add_argument("--sort-keys", action="store_true")
    args = p.parse_args()
    raw = Path(args.file).read_text(encoding="utf-8") if args.file else sys.stdin.read()
    data = json.loads(raw)
    if args.minify:
        print(json.dumps(data, separators=(",", ":"), sort_keys=args.sort_keys, ensure_ascii=False))
    else:
        print(json.dumps(data, indent=args.indent, sort_keys=args.sort_keys, ensure_ascii=False))

if __name__ == "__main__":
    main()
