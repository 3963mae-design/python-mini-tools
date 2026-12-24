import argparse
from pathlib import Path

def tree(root: Path, prefix: str = "", depth: int = 3):
    if depth <= 0:
        return
    entries = sorted(root.iterdir(), key=lambda p: (not p.is_dir(), p.name.lower()))
    for idx, entry in enumerate(entries):
        conn = "└── " if idx == len(entries) - 1 else "├── "
        print(prefix + conn + entry.name)
        if entry.is_dir():
            ext = "    " if idx == len(entries) - 1 else "│   "
            tree(entry, prefix + ext, depth - 1)

def main():
    p = argparse.ArgumentParser(description="Print directory tree.")
    p.add_argument("path", nargs="?", default=".")
    p.add_argument("--depth", type=int, default=3)
    args = p.parse_args()
    root = Path(args.path)
    print(root.name)
    tree(root, "", args.depth)

if __name__ == "__main__":
    main()
