import argparse

def main():
    p = argparse.ArgumentParser(description="Estimate hourly wage from annual salary.")
    p.add_argument("annual", type=float)
    p.add_argument("hours_per_week", type=float)
    args = p.parse_args()
    a = args.annual
    hpw = args.hours_per_week
    print(f'Monthly: {a/12:,.2f}\nWeekly: {a/52:,.2f}\nHourly: {a/(52*hpw):,.2f}')

if __name__ == "__main__":
    main()
