import argparse

def format_duration(seconds: int) -> str:
    neg = seconds < 0
    s = abs(seconds)
    d, s = divmod(s, 86400)
    h, s = divmod(s, 3600)
    m, s = divmod(s, 60)
    parts = [f"{v}{u}" for v, u in ((d, "d"), (h, "h"), (m, "m"), (s, "s")) if v or (u == "s" and not any((d, h, m)))]
    return ("-" if neg else "") + " ".join(parts)

def main():
    p = argparse.ArgumentParser(description="Format seconds into readable duration.")
    p.add_argument("seconds", type=int)
    args = p.parse_args()
    print(format_duration(args.seconds))

if __name__ == "__main__":
    main()
