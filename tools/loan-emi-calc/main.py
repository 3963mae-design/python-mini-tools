import argparse

def main():
    p = argparse.ArgumentParser(description="Loan EMI calculator.")
    p.add_argument("principal", type=float)
    p.add_argument("annual_rate", type=float, help="Annual rate in percent")
    p.add_argument("months", type=int)
    args = p.parse_args()
    r = args.annual_rate / 100.0 / 12.0
    if r == 0:
        emi = args.principal / args.months
    else:
        emi = args.principal * r * (1 + r) ** args.months / ((1 + r) ** args.months - 1)
    total = emi * args.months
    print(f"Monthly EMI:    {emi:,.2f}")
    print(f"Total payment:  {total:,.2f}")
    print(f"Total interest: {total - args.principal:,.2f}")

if __name__ == "__main__":
    main()
