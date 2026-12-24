import argparse
from datetime import date

def main():
    p = argparse.ArgumentParser(description="Calculate age from birth date (YYYY-MM-DD).")
    p.add_argument("dob", help="Date of birth (YYYY-MM-DD)")
    args = p.parse_args()
    born = date.fromisoformat(args.dob)
    today = date.today()
    years = today.year - born.year - ((today.month, today.day) < (born.month, born.day))
    next_bday = born.replace(year=today.year)
    if next_bday < today:
        next_bday = born.replace(year=today.year + 1)
    print(f"Age: {years} years ({(today - born).days} days lived)")
    print(f"Next birthday in: {(next_bday - today).days} days")

if __name__ == "__main__":
    main()
