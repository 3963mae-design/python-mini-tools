import argparse

def main():
    p = argparse.ArgumentParser(description="Calculate simple interest I = P * r * t.")
    p.add_argument("principal", type=float)
    p.add_argument("rate_pct", type=float)
    p.add_argument("years", type=float)
    args = p.parse_args()
    p = args.principal
    r = args.rate_pct
    t = args.years
    i=p*(r/100)*t
    print(f'Interest: {i:,.2f}\nTotal: {p+i:,.2f}')

if __name__ == "__main__":
    main()
