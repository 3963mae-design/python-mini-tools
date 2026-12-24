import argparse

def main():
    p = argparse.ArgumentParser(description="Calculate volume and surface area of a rectangular prism.")
    p.add_argument("length", type=float)
    p.add_argument("width", type=float)
    p.add_argument("height", type=float)
    args = p.parse_args()
    l = args.length
    w = args.width
    h = args.height
    print(f'Volume: {l*w*h:.4f}\nSurface area: {2*(l*w+w*h+h*l):.4f}')

if __name__ == "__main__":
    main()
