import argparse

def main():
    p = argparse.ArgumentParser(description="Estimate years to double an investment using the Rule of 72.")
    p.add_argument("rate_pct", type=float)
    args = p.parse_args()
    r = args.rate_pct
    import math
    print(f'Rule of 72: {72/r:.2f} years\nExact: {math.log(2)/math.log(1+r/100):.2f} years')

if __name__ == "__main__":
    main()
