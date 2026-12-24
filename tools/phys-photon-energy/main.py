import argparse

def main():
    p = argparse.ArgumentParser(description="Calculate photon energy E = h * f (in Joules and eV).")
    p.add_argument("freq", type=float)
    args = p.parse_args()
    f = args.freq
    h=6.62607015e-34
    e=1.602176634e-19
    j=h*f
    print(f'Energy: {j:.6e} J ({j/e:.6g} eV)')

if __name__ == "__main__":
    main()
