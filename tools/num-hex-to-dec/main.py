import argparse

def main():
    p = argparse.ArgumentParser(description="Convert an integer from hex (base 16) to dec (base 10).")
    p.add_argument("value", help="Integer in base 16")
    args = p.parse_args()
    val = int(args.value, 16)
    print(format(val, "d"))

if __name__ == "__main__":
    main()
