import argparse

def main():
    p = argparse.ArgumentParser(description="Bill and tip splitter.")
    p.add_argument("bill", type=float)
    p.add_argument("--tip", type=float, default=15.0, help="Tip percentage")
    p.add_argument("--people", type=int, default=1)
    args = p.parse_args()
    tip_amt = args.bill * args.tip / 100.0
    total = args.bill + tip_amt
    print(f"Tip:        {tip_amt:.2f}")
    print(f"Total:      {total:.2f}")
    print(f"Per person: {total / max(1, args.people):.2f}")

if __name__ == "__main__":
    main()
