import argparse

def main():
    p = argparse.ArgumentParser(description="Calculate sale price and savings after a discount.")
    p.add_argument("price", type=float)
    p.add_argument("discount_pct", type=float)
    args = p.parse_args()
    p = args.price
    d = args.discount_pct
    save=p*d/100
    print(f'Savings: {save:,.2f}\nFinal price: {p-save:,.2f}')

if __name__ == "__main__":
    main()
