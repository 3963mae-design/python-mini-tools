import argparse, re, sys
from collections import Counter

def normalize(text: str) -> str:
    return re.sub(r"[^a-z0-9]", "", text.lower())

def main():
    p = argparse.ArgumentParser(description="Check if two strings are anagrams.")
    p.add_argument("first")
    p.add_argument("second")
    args = p.parse_args()
    ok = Counter(normalize(args.first)) == Counter(normalize(args.second))
    print(f"Anagram: {ok}")
    sys.exit(0 if ok else 1)

if __name__ == "__main__":
    main()
