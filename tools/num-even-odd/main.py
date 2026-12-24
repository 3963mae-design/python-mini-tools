import argparse

def main():
    p = argparse.ArgumentParser(description="Check whether an integer is even or odd.")
    p.add_argument("n", type=int)
    args = p.parse_args()
    n = args.n
    print('even' if n % 2 == 0 else 'odd')

if __name__ == "__main__":
    main()
