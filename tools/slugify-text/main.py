import argparse, re, sys, unicodedata

def slugify(text: str, sep: str = "-") -> str:
    norm = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode("ascii")
    norm = re.sub(r"[^\w\s-]", "", norm.lower()).strip()
    return re.sub(r"[-\s_]+", sep, norm)

def main():
    p = argparse.ArgumentParser(description="Generate URL-friendly slugs.")
    p.add_argument("text", nargs="?", help="Input text (or stdin)")
    p.add_argument("--sep", default="-", help="Separator character")
    args = p.parse_args()
    text = args.text if args.text is not None else sys.stdin.read()
    print(slugify(text, args.sep))

if __name__ == "__main__":
    main()
