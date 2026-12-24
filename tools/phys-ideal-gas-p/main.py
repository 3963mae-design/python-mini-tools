import argparse

def main():
    p = argparse.ArgumentParser(description="Calculate pressure P = nRT / V (SI units).")
    p.add_argument("moles", type=float)
    p.add_argument("temp_k", type=float)
    p.add_argument("vol_m3", type=float)
    args = p.parse_args()
    n = args.moles
    T = args.temp_k
    V = args.vol_m3
    R=8.314462618
    print(f'Pressure: {n*R*T/V:.4f} Pa')

if __name__ == "__main__":
    main()
