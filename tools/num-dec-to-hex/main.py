import argparse

def main():
    p = argparse.ArgumentParser(description="Convert an integer from dec (base 10) to hex (base 16).")
    p.add_argument("value", help="Integer in base 10")
    args = p.parse_args()
    val = int(args.value, 10)
    print(format(val, "x"))

if __name__ == "__main__":
    main()
