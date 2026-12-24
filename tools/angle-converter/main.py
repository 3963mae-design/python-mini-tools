import argparse, math

def main():
    p = argparse.ArgumentParser(description="Angle unit converter (deg, rad, grad).")
    p.add_argument("value", type=float)
    p.add_argument("src", choices=["deg", "rad", "grad"])
    p.add_argument("dst", choices=["deg", "rad", "grad"])
    args = p.parse_args()
    deg = args.value if args.src == "deg" else math.degrees(args.value) if args.src == "rad" else args.value * 0.9
    out = deg if args.dst == "deg" else math.radians(deg) if args.dst == "rad" else deg / 0.9
    print(f"{out:.6f} {args.dst}")

if __name__ == "__main__":
    main()
