import argparse, statistics, sys

def main():
    p = argparse.ArgumentParser(description="Summary statistics for numbers.")
    p.add_argument("nums", nargs="*", type=float, help="Numbers (or read from stdin)")
    args = p.parse_args()
    nums = args.nums if args.nums else [float(x) for x in sys.stdin.read().split()]
    if not nums:
        raise SystemExit("No numbers provided.")
    print(f"count:  {len(nums)}")
    print(f"min:    {min(nums):.4f}")
    print(f"max:    {max(nums):.4f}")
    print(f"sum:    {sum(nums):.4f}")
    print(f"mean:   {statistics.mean(nums):.4f}")
    print(f"median: {statistics.median(nums):.4f}")
    print(f"stdev:  {statistics.stdev(nums):.4f}" if len(nums) > 1 else "stdev:  N/A")

if __name__ == "__main__":
    main()
