import argparse, json, sys, urllib.parse

def main():
    p = argparse.ArgumentParser(description="Parse URL query string into JSON.")
    p.add_argument("url_or_query", nargs="?", help="URL or query string (or stdin)")
    args = p.parse_args()
    raw = (args.url_or_query if args.url_or_query is not None else sys.stdin.read()).strip()
    qs = urllib.parse.urlparse(raw).query if "?" in raw else raw.lstrip("?")
    print(json.dumps(urllib.parse.parse_qs(qs), indent=2))

if __name__ == "__main__":
    main()
