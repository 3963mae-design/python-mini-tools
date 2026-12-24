import argparse

def main():
    p = argparse.ArgumentParser(description="Estimate annual salary from hourly wage.")
    p.add_argument("hourly", type=float)
    p.add_argument("hours_per_week", type=float)
    args = p.parse_args()
    h = args.hourly
    hpw = args.hours_per_week
    print(f'Weekly: {h*hpw:,.2f}\nMonthly: {h*hpw*52/12:,.2f}\nAnnual: {h*hpw*52:,.2f}')

if __name__ == "__main__":
    main()
