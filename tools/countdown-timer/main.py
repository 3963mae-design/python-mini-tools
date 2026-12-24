import argparse, time

def main():
    p = argparse.ArgumentParser(description="Terminal countdown timer.")
    p.add_argument("seconds", type=int)
    args = p.parse_args()
    for rem in range(args.seconds, 0, -1):
        print(f"\rTime left: {rem:4d}s", end="", flush=True)
        time.sleep(1)
    print("\rDone!           ")

if __name__ == "__main__":
    main()
