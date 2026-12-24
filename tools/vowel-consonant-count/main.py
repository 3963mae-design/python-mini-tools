import argparse, sys

def main():
    p = argparse.ArgumentParser(description="Count vowels, consonants, digits, and symbols.")
    p.add_argument("text", nargs="?", help="Input text (or stdin)")
    args = p.parse_args()
    text = args.text if args.text is not None else sys.stdin.read()
    vowels = sum(1 for c in text.lower() if c in "aeiou")
    consonants = sum(1 for c in text.lower() if c.isalpha() and c not in "aeiou")
    digits = sum(1 for c in text if c.isdigit())
    spaces = sum(1 for c in text if c.isspace())
    other = len(text) - vowels - consonants - digits - spaces
    print(f"vowels={vowels} consonants={consonants} digits={digits} spaces={spaces} other={other}")

if __name__ == "__main__":
    main()
