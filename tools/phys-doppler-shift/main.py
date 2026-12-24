import argparse

def main():
    p = argparse.ArgumentParser(description="Calculate observed frequency for a moving sound source.")
    p.add_argument("freq", type=float)
    p.add_argument("src_speed", type=float)
    args = p.parse_args()
    f = args.freq
    vs = args.src_speed
    v=343.0
    print(f'Approaching: {f*v/(v-vs):.2f} Hz\nReceding: {f*v/(v+vs):.2f} Hz')

if __name__ == "__main__":
    main()
