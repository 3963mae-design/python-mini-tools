import argparse, math

def main():
    p = argparse.ArgumentParser(description="Triangle solver using Heron's formula and law of cosines.")
    p.add_argument("a", type=float)
    p.add_argument("b", type=float)
    p.add_argument("c", type=float)
    args = p.parse_args()
    a, b, c = args.a, args.b, args.c
    if a + b <= c or a + c <= b or b + c <= a:
        raise SystemExit("Invalid triangle side lengths.")
    s = (a + b + c) / 2
    area = math.sqrt(s * (s - a) * (s - b) * (s - c))
    ang = lambda x, y, z: math.degrees(math.acos(max(-1.0, min(1.0, (x*x + y*y - z*z) / (2*x*y)))))
    print(f"Perimeter: {a + b + c:.4f}")
    print(f"Area:      {area:.4f}")
    print(f"Angles:    A={ang(b,c,a):.2f} deg, B={ang(a,c,b):.2f} deg, C={ang(a,b,c):.2f} deg")

if __name__ == "__main__":
    main()
