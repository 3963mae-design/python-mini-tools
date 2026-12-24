import argparse, cmath

def main():
    p = argparse.ArgumentParser(description="Solve ax^2 + bx + c = 0.")
    p.add_argument("a", type=float)
    p.add_argument("b", type=float)
    p.add_argument("c", type=float)
    args = p.parse_args()
    if args.a == 0:
        raise SystemExit("Coefficient 'a' must be non-zero.")
    disc = args.b ** 2 - 4 * args.a * args.c
    r1 = (-args.b + cmath.sqrt(disc)) / (2 * args.a)
    r2 = (-args.b - cmath.sqrt(disc)) / (2 * args.a)
    fmt = lambda z: f"{z.real:.4f}" if abs(z.imag) < 1e-12 else f"{z.real:.4f}{z.imag:+.4f}j"
    print(f"Discriminant: {disc:.4f}")
    print(f"Root 1: {fmt(r1)}")
    print(f"Root 2: {fmt(r2)}")

if __name__ == "__main__":
    main()
