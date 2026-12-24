import argparse, calendar
from datetime import date

def main():
    today = date.today()
    p = argparse.ArgumentParser(description="Display a calendar month or year.")
    p.add_argument("--year", type=int, default=today.year)
    p.add_argument("--month", type=int, default=today.month)
    p.add_argument("--full-year", action="store_true")
    args = p.parse_args()
    if args.full_year:
        print(calendar.calendar(args.year))
    else:
        print(calendar.month(args.year, args.month))

if __name__ == "__main__":
    main()
