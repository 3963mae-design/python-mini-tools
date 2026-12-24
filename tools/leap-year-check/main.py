import argparse, calendar

def main():
    p = argparse.ArgumentParser(description="Check leap years.")
    p.add_argument("years", type=int, nargs="+")
    args = p.parse_args()
    for y in args.years:
        print(f"{y}: {'leap year' if calendar.isleap(y) else 'common year'}")

if __name__ == "__main__":
    main()
