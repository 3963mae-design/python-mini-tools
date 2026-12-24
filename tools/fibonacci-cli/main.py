import argparse

def fib_list(n: int) -> list[int]:
    seq = []
    a, b = 0, 1
    for _ in range(max(0, n)):
        seq.append(a)
        a, b = b, a + b
    return seq

def main():
    p = argparse.ArgumentParser(description="Fibonacci sequence generator.")
    p.add_argument("n", type=int, help="Number of terms")
    p.add_argument("--last-only", action="store_true")
    args = p.parse_args()
    seq = fib_list(args.n)
    if args.last_only:
        print(seq[-1] if seq else 0)
    else:
        print(", ".join(map(str, seq)))

if __name__ == "__main__":
    main()
