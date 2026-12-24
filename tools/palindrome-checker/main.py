import argparse, re, sys

def is_palindrome(text: str) -> bool:
    cleaned = re.sub(r"[^a-z0-9]", "", text.lower())
    return cleaned == cleaned[::-1]

def main():
    p = argparse.ArgumentParser(description="Check if input text is a palindrome.")
    p.add_argument("text", nargs="?", help="Input text (or stdin)")
    args = p.parse_args()
    text = (args.text if args.text is not None else sys.stdin.read()).strip()
    result = is_palindrome(text)
    print(f"Palindrome: {result}")
    sys.exit(0 if result else 1)

if __name__ == "__main__":
    main()
