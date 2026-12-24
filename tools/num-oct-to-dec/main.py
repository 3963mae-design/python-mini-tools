import argparse

def main():
    p = argparse.ArgumentParser(description="Convert an integer from oct (base 8) to dec (base 10).")
    p.add_argument("value", help="Integer in base 8")
    args = p.parse_args()
    val = int(args.value, 8)
    print(format(val, "d"))

if __name__ == "__main__":
    main()
