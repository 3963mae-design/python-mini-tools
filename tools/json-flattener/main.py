import argparse, json, sys
from pathlib import Path

def flatten(obj, prefix="", out=None):
    if out is None:
        out = {}
    if isinstance(obj, dict):
        for k, v in obj.items():
            flatten(v, f"{prefix}.{k}" if prefix else str(k), out)
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            flatten(v, f"{prefix}.{i}" if prefix else str(i), out)
    else:
        out[prefix] = obj
    return out

def main():
    p = argparse.ArgumentParser(description="Flatten nested JSON.")
    p.add_argument("file", nargs="?", help="JSON file (or stdin)")
    args = p.parse_args()
    raw = Path(args.file).read_text(encoding="utf-8") if args.file else sys.stdin.read()
    print(json.dumps(flatten(json.loads(raw)), indent=2))

if __name__ == "__main__":
    main()
