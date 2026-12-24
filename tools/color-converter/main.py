import argparse

def main():
    p = argparse.ArgumentParser(description="Convert HEX (#RRGGBB) <-> RGB (R,G,B).")
    p.add_argument("color", help="#ff8800 or 255,136,0")
    args = p.parse_args()
    c = args.color.strip()
    if c.startswith("#") or len(c) == 6:
        h = c.lstrip("#")
        r, g, b = int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)
        print(f"rgb({r}, {g}, {b})")
    else:
        r, g, b = [int(x) for x in c.split(",")]
        print(f"#{r:02x}{g:02x}{b:02x}")

if __name__ == "__main__":
    main()
