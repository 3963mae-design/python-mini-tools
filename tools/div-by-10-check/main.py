import argparse

def main():
    p = argparse.ArgumentParser(description="Check whether one or more integers are divisible by 10.")
    p.add_argument("nums", type=int, nargs="+")
    args = p.parse_args()
    for n in args.nums:
        print(f"{n}: {'divisible' if n % 10 == 0 else f'not divisible (rem={n % 10})'}")

if __name__ == "__main__":
    main()
