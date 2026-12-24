import argparse, configparser, json, sys
from pathlib import Path

def main():
    p = argparse.ArgumentParser(description="Convert INI configuration to JSON.")
    p.add_argument("file", nargs="?", help="INI file (or stdin)")
    args = p.parse_args()
    raw = Path(args.file).read_text(encoding="utf-8") if args.file else sys.stdin.read()
    cp = configparser.ConfigParser()
    cp.read_string(raw)
    data = {sec: dict(cp[sec]) for sec in cp.sections()}
    print(json.dumps(data, indent=2))

if __name__ == "__main__":
    main()
