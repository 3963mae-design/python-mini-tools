import argparse
from datetime import date, timedelta

def main():
    p = argparse.ArgumentParser(description="Days between two YYYY-MM-DD dates.")
    p.add_argument("start")
    p.add_argument("end")
    args = p.parse_args()
    d1, d2 = date.fromisoformat(args.start), date.fromisoformat(args.end)
    if d1 > d2:
        d1, d2 = d2, d1
    total = (d2 - d1).days
    biz = sum(1 for i in range(total) if (d1 + timedelta(days=i)).weekday() < 5)
    print(f"Days: {total} ({total / 7:.2f} weeks)")
    print(f"Business days: {biz}")

if __name__ == "__main__":
    main()
