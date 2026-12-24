import argparse, re, sys

def split_words(text: str) -> list[str]:
    text = re.sub(r"([a-z0-9])([A-Z])", r"\1 \2", text)
    return [w.lower() for w in re.split(r"[\s_\-]+", text.strip()) if w]

def convert(text: str, mode: str) -> str:
    w = split_words(text)
    if mode == "snake":
        return "_".join(w)
    if mode == "kebab":
        return "-".join(w)
    if mode == "camel":
        return w[0] + "".join(x.title() for x in w[1:]) if w else ""
    if mode == "pascal":
        return "".join(x.title() for x in w)
    if mode == "upper":
        return "_".join(x.upper() for x in w)
    if mode == "title":
        return " ".join(x.title() for x in w)
    return text

def main():
    p = argparse.ArgumentParser(description="Convert identifier/text casing.")
    p.add_argument("mode", choices=["snake", "kebab", "camel", "pascal", "upper", "title"])
    p.add_argument("text", nargs="?", help="Input text (or stdin)")
    args = p.parse_args()
    text = args.text if args.text is not None else sys.stdin.read()
    print(convert(text, args.mode))

if __name__ == "__main__":
    main()
