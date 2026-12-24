import argparse

def main():
    p = argparse.ArgumentParser(description="Add sales tax to a subtotal price.")
    p.add_argument("subtotal", type=float)
    p.add_argument("tax_pct", type=float)
    args = p.parse_args()
    s = args.subtotal
    t = args.tax_pct
    tax=s*t/100
    print(f'Tax: {tax:,.2f}\nTotal: {s+tax:,.2f}')

if __name__ == "__main__":
    main()
