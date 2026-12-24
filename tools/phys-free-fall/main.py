import argparse

def main():
    p = argparse.ArgumentParser(description="Calculate fall distance and final speed after time t.")
    p.add_argument("time", type=float)
    args = p.parse_args()
    t = args.time
    g=9.80665
    print(f'Distance: {0.5*g*t*t:.4f} m\nFinal velocity: {g*t:.4f} m/s')

if __name__ == "__main__":
    main()
