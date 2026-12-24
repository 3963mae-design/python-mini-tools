import argparse

def main():
    p = argparse.ArgumentParser(description="Calculate profit, margin %, and markup %.")
    p.add_argument("cost", type=float)
    p.add_argument("revenue", type=float)
    args = p.parse_args()
    c = args.cost
    r = args.revenue
    prof=r-c
    print(f'Profit: {prof:,.2f}\nMargin: {prof/r*100:.2f}%\nMarkup: {prof/c*100:.2f}%')

if __name__ == "__main__":
    main()
