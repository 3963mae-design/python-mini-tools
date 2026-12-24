import argparse, re

def main():
    p = argparse.ArgumentParser(description="Bump semantic version numbers.")
    p.add_argument("version", help="Current version (e.g. 1.2.3)")
    p.add_argument("part", choices=["major", "minor", "patch"])
    args = p.parse_args()
    m = re.match(r"^v?(\d+)\.(\d+)\.(\d+)$", args.version.strip())
    if not m:
        raise SystemExit("Invalid semver format (expected X.Y.Z).")
    maj, mn, pat = map(int, m.groups())
    if args.part == "major":
        maj, mn, pat = maj + 1, 0, 0
    elif args.part == "minor":
        mn, pat = mn + 1, 0
    else:
        pat += 1
    prefix = "v" if args.version.startswith("v") else ""
    print(f"{prefix}{maj}.{mn}.{pat}")

if __name__ == "__main__":
    main()
