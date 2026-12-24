import argparse

def main():
    p = argparse.ArgumentParser(description="Calculate Return on Investment (ROI %).")
    p.add_argument("invested", type=float)
    p.add_argument("returned", type=float)
    args = p.parse_args()
    inv = args.invested
    ret = args.returned
    gain=ret-inv
    print(f'Net gain: {gain:,.2f}\nROI: {gain/inv*100:.2f}%')

if __name__ == "__main__":
    main()
