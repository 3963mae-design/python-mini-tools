import argparse

def main():
    p = argparse.ArgumentParser(description="Calculate Compound Annual Growth Rate (CAGR).")
    p.add_argument("start", type=float)
    p.add_argument("end", type=float)
    p.add_argument("years", type=float)
    args = p.parse_args()
    s = args.start
    e = args.end
    y = args.years
    cagr=(e/s)**(1/y)-1
    print(f'CAGR: {cagr*100:.2f}%')

if __name__ == "__main__":
    main()
