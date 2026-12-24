import argparse

def main():
    p = argparse.ArgumentParser(description="Generate Collatz sequence for n.")
    p.add_argument("n", type=int)
    args = p.parse_args()
    n = args.n
    if n < 1:
        raise SystemExit("n must be >= 1")
    seq = [n]
    while n != 1:
        n = n // 2 if n % 2 == 0 else 3 * n + 1
        seq.append(n)
    print(f"Steps: {len(seq) - 1} | Peak: {max(seq)}")
    print(" -> ".join(map(str, seq)))

if __name__ == "__main__":
    main()
