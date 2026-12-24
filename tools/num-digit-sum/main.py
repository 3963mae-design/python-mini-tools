import argparse

def main():
    p = argparse.ArgumentParser(description="Compute the sum of digits of an integer.")
    p.add_argument("n", type=int)
    args = p.parse_args()
    n = args.n
    print(sum(int(c) for c in str(abs(n))))

if __name__ == "__main__":
    main()
