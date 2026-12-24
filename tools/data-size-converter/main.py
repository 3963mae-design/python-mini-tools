import argparse

UNITS = {
    "B": 1, "KB": 10**3, "MB": 10**6, "GB": 10**9, "TB": 10**12,
    "KiB": 1024, "MiB": 1024**2, "GiB": 1024**3, "TiB": 1024**4,
}

def main():
    p = argparse.ArgumentParser(description="Data storage unit converter.")
    p.add_argument("value", type=float)
    p.add_argument("src", choices=list(UNITS))
    p.add_argument("dst", choices=list(UNITS))
    args = p.parse_args()
    res = args.value * UNITS[args.src] / UNITS[args.dst]
    print(f"{res:.6g} {args.dst}")

if __name__ == "__main__":
    main()
