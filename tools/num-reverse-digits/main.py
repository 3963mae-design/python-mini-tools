import argparse

def main():
    p = argparse.ArgumentParser(description="Reverse the digits of an integer.")
    p.add_argument("n", type=int)
    args = p.parse_args()
    n = args.n
    s=str(abs(n))[::-1]
    print(('-' if n<0 else '')+str(int(s)))

if __name__ == "__main__":
    main()
