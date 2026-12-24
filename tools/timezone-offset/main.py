import argparse
from datetime import datetime, timedelta, timezone

def main():
    p = argparse.ArgumentParser(description="Convert UTC time to a target hour offset.")
    p.add_argument("time", help="HH:MM in UTC")
    p.add_argument("offset", type=float, help="Target UTC offset in hours (e.g. 7 for Bangkok)")
    args = p.parse_args()
    hh, mm = map(int, args.time.split(":"))
    dt = datetime(2026, 1, 1, hh, mm, tzinfo=timezone.utc)
    target = dt.astimezone(timezone(timedelta(hours=args.offset)))
    print(target.strftime("%H:%M (UTC%+g)" % args.offset if False else "%H:%M"))

if __name__ == "__main__":
    main()
