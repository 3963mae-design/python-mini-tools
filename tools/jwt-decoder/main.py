import argparse, base64, json, sys

def b64url_decode(part: str) -> str:
    padded = part + "=" * (-len(part) % 4)
    return base64.urlsafe_b64decode(padded).decode("utf-8")

def main():
    p = argparse.ArgumentParser(description="Inspect JWT header and payload (no signature check).")
    p.add_argument("token", nargs="?", help="JWT token (or stdin)")
    args = p.parse_args()
    token = (args.token if args.token is not None else sys.stdin.read()).strip()
    parts = token.split(".")
    if len(parts) < 2:
        raise SystemExit("Invalid JWT format.")
    print("Header:")
    print(json.dumps(json.loads(b64url_decode(parts[0])), indent=2))
    print("Payload:")
    print(json.dumps(json.loads(b64url_decode(parts[1])), indent=2))

if __name__ == "__main__":
    main()
