import argparse, math

def is_prime(n: int) -> bool:
    if n < 2:
        return False
    if n in (2, 3):
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False
    for i in range(5, math.isqrt(n) + 1, 6):
        if n % i == 0 or n % (i + 2) == 0:
            return False
    return True

def main():
    p = argparse.ArgumentParser(description="Prime number checker and lister.")
    p.add_argument("n", type=int)
    p.add_argument("--list", action="store_true", help="List all primes up to n")
    args = p.parse_args()
    if args.list:
        print(" ".join(str(x) for x in range(2, args.n + 1) if is_prime(x)))
    else:
        print(f"{args.n} is {'prime' if is_prime(args.n) else 'not prime'}")

if __name__ == "__main__":
    main()
