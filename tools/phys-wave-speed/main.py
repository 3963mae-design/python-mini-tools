import argparse

def main():
    p = argparse.ArgumentParser(description="Calculate wave speed v = f * lambda.")
    p.add_argument("freq", type=float)
    p.add_argument("wavelength", type=float)
    args = p.parse_args()
    f = args.freq
    wl = args.wavelength
    print(f'Wave speed: {f * wl:.4f} m/s')

if __name__ == "__main__":
    main()
