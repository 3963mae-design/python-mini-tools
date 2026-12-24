import argparse
from datetime import datetime, timedelta

def main():
    p = argparse.ArgumentParser(description="Generate a Pomodoro session schedule.")
    p.add_argument("--sessions", type=int, default=4)
    p.add_argument("--focus", type=int, default=25)
    p.add_argument("--break-min", type=int, default=5)
    args = p.parse_args()
    cur = datetime.now()
    for i in range(1, args.sessions + 1):
        end = cur + timedelta(minutes=args.focus)
        print(f"Session {i}: {cur:%H:%M} - {end:%H:%M} (Focus {args.focus}m)")
        cur = end
        if i < args.sessions:
            bend = cur + timedelta(minutes=args.break_min)
            print(f"  Break:   {cur:%H:%M} - {bend:%H:%M} ({args.break_min}m)")
            cur = bend

if __name__ == "__main__":
    main()
