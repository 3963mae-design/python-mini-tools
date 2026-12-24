import argparse, sys

def main():
    p = argparse.ArgumentParser(description="Create a boxed ASCII banner.")
    p.add_argument("text", nargs="?", help="Banner text (or stdin)")
    p.add_argument("--char", default="#", help="Border character")
    args = p.parse_args()
    lines = (args.text if args.text is not None else sys.stdin.read()).splitlines() or [""]
    width = max(len(ln) for ln in lines)
    ch = args.char[0]
    border = ch * (width + 4)
    print(border)
    for ln in lines:
        print(f"{ch} {ln.ljust(width)} {ch}")
    print(border)

if __name__ == "__main__":
    main()
