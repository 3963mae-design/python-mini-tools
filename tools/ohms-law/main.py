import argparse

def main():
    p = argparse.ArgumentParser(description="Ohm's Law calculator (supply any two of -v, -i, -r).")
    p.add_argument("-v", "--voltage", type=float)
    p.add_argument("-i", "--current", type=float)
    p.add_argument("-r", "--resistance", type=float)
    args = p.parse_args()
    v, i, r = args.voltage, args.current, args.resistance
    if v is not None and i is not None:
        r = v / i
    elif v is not None and r is not None:
        i = v / r
    elif i is not None and r is not None:
        v = i * r
    else:
        raise SystemExit("Please provide exactly two values among -v, -i, -r.")
    print(f"Voltage (V):    {v:.4f} V")
    print(f"Current (I):    {i:.4f} A")
    print(f"Resistance (R): {r:.4f} Ohm")
    print(f"Power (P):      {v * i:.4f} W")

if __name__ == "__main__":
    main()
