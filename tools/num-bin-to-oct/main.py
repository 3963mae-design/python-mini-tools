import argparse

def main():
    p = argparse.ArgumentParser(description="Convert an integer from bin (base 2) to oct (base 8).")
    p.add_argument("value", help="Integer in base 2")
    args = p.parse_args()
    val = int(args.value, 2)
    print(format(val, "o"))

if __name__ == "__main__":
    main()
