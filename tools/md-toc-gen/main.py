import argparse, re, sys
from pathlib import Path

def slug(title: str) -> str:
    return re.sub(r"[^\w\s-]", "", title.lower()).strip().replace(" ", "-")

def main():
    p = argparse.ArgumentParser(description="Generate Markdown Table of Contents.")
    p.add_argument("file", nargs="?", help="Markdown file (or stdin)")
    args = p.parse_args()
    text = Path(args.file).read_text(encoding="utf-8") if args.file else sys.stdin.read()
    for line in text.splitlines():
        m = re.match(r"^(#{1,6})\s+(.*)$", line)
        if m:
            lvl = len(m.group(1)) - 1
            title = m.group(2).strip()
            print(f"{'  ' * lvl}- [{title}](#{slug(title)})")

if __name__ == "__main__":
    main()
