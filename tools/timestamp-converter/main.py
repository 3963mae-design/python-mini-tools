import argparse
from datetime import datetime, timezone

def main():
    p = argparse.ArgumentParser(description="Unix timestamp <-> ISO-8601 UTC converter.")
    p.add_argument("value", nargs="?", help="Unix epoch or ISO string (defaults to now)")
    args = p.parse_args()
    if not args.value:
        now = datetime.now(timezone.utc)
        print(f"epoch: {int(now.timestamp())}")
        print(f"iso:   {now.isoformat()}")
        return
    try:
        ts = float(args.value)
        print(datetime.fromtimestamp(ts, tz=timezone.utc).isoformat())
    except ValueError:
        dt = datetime.fromisoformat(args.value.replace("Z", "+00:00"))
        if dt.tzinfo is None:
            dt = dt.replace(tzinfo=timezone.utc)
        print(int(dt.timestamp()))

if __name__ == "__main__":
    main()
