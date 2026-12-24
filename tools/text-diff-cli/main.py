import argparse, difflib
from pathlib import Path

def main():
    p = argparse.ArgumentParser(description="Show unified diff between two files.")
    p.add_argument("file_a")
    p.add_argument("file_b")
    args = p.parse_args()
    a = Path(args.file_a).read_text(encoding="utf-8").splitlines(keepends=True)
    b = Path(args.file_b).read_text(encoding="utf-8").splitlines(keepends=True)
    sys.stdout.writelines(difflib.unified_diff(a, b, fromfile=args.file_a, tofile=args.file_b))

import sys
if __name__ == "__main__":
    main()
