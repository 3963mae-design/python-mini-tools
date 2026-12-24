import argparse

def main():
    p = argparse.ArgumentParser(description="Compound interest calculator.")
    p.add_argument("principal", type=float)
    p.add_argument("rate", type=float, help="Annual interest rate in percent")
    p.add_argument("years", type=float)
    p.add_argument("-n", "--compounds", type=int, default=12, help="Compounds per year")
    args = p.parse_args()
    r = args.rate / 100.0
    amount = args.principal * (1 + r / args.compounds) ** (args.compounds * args.years)
    print(f"Final amount: {amount:,.2f}")
    print(f"Interest:     {amount - args.principal:,.2f}")

if __name__ == "__main__":
    main()
