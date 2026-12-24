import argparse

def main():
    p = argparse.ArgumentParser(description="Calculate wavelength lambda = v / f.")
    p.add_argument("speed", type=float)
    p.add_argument("freq", type=float)
    args = p.parse_args()
    v = args.speed
    f = args.freq
    print(f'Wavelength: {v / f:.6g} m')

if __name__ == "__main__":
    main()
