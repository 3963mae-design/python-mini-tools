import argparse

def main():
    p = argparse.ArgumentParser(description="Calculate percentage change from old to new value.")
    p.add_argument("old", type=float)
    p.add_argument("new", type=float)
    args = p.parse_args()
    o = args.old
    n = args.new
    print(f'Change: {(n-o)/o*100:+.2f}% (diff={n-o:+.4g})')

if __name__ == "__main__":
    main()
