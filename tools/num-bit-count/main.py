import argparse

def main():
    p = argparse.ArgumentParser(description="Count set bits (popcount) in the binary representation of an integer.")
    p.add_argument("n", type=int)
    args = p.parse_args()
    n = args.n
    print(f'bin={bin(n)} popcount={abs(n).bit_count()}')

if __name__ == "__main__":
    main()
