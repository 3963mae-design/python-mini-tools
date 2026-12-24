import argparse

def main():
    p = argparse.ArgumentParser(description="Calculate break-even units from fixed cost, price, and unit cost.")
    p.add_argument("fixed", type=float)
    p.add_argument("price", type=float)
    p.add_argument("unit_cost", type=float)
    args = p.parse_args()
    f = args.fixed
    p = args.price
    c = args.unit_cost
    print(f'Break-even units: {f/(p-c):,.2f}')

if __name__ == "__main__":
    main()
