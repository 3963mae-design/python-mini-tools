import argparse, json, sys
from pathlib import Path

def parse_env(text: str) -> dict[str, str]:
    out = {}
    for line in text.splitlines():
        s = line.strip()
        if not s or s.startswith("#") or "=" not in s:
            continue
        k, v = s.split("=", 1)
        out[k.strip()] = v.strip().strip('"').strip("'")
    return out

def main():
    p = argparse.ArgumentParser(description="Parse .env content into JSON.")
    p.add_argument("file", nargs="?", help=".env file (or stdin)")
    args = p.parse_args()
    text = Path(args.file).read_text(encoding="utf-8") if args.file else sys.stdin.read()
    print(json.dumps(parse_env(text), indent=2))

if __name__ == "__main__":
    main()
