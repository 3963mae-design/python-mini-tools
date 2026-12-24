import argparse

def main():
    p = argparse.ArgumentParser(description="Extract pre-tax amount and VAT from a VAT-inclusive price.")
    p.add_argument("gross", type=float)
    p.add_argument("vat_pct", type=float)
    args = p.parse_args()
    g = args.gross
    v = args.vat_pct
    net=g/(1+v/100)
    print(f'Net: {net:,.2f}\nVAT: {g-net:,.2f}')

if __name__ == "__main__":
    main()
