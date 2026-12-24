import argparse

def factorize(n: int) -> list[int]:
    factors = []
    d = 2
    while d * d <= n:
        while n % d == 0:
            factors.append(d)
            n //= d
        d += 1 if d == 2 else 2
    if n > 1:
        factors.append(n)
    return factors

def main():
    p = argparse.ArgumentParser(description="Prime factorization tool.")
    p.add_argument("n", type=int)
    args = p.parse_args()
    if args.n < 2:
        print(f"{args.n}: no prime factors")
        return
    fs = factorize(args.n)
    print(f"{args.n} = {' * '.join(map(str, fs))}")

if __name__ == "__main__":
    main()
