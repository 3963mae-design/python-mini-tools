import argparse

def octal_to_sym(oct_str: str) -> str:
    bits = {"0": "---", "1": "--x", "2": "-w-", "3": "-wx", "4": "r--", "5": "r-x", "6": "rw-", "7": "rwx"}
    return "".join(bits[d] for d in oct_str[-3:])

def sym_to_octal(sym: str) -> str:
    if len(sym) != 9:
        raise SystemExit("Symbolic mode must be 9 chars, e.g. rwxr-xr-x")
    out = []
    for i in range(0, 9, 3):
        chunk = sym[i:i+3]
        val = (4 if chunk[0] == "r" else 0) + (2 if chunk[1] == "w" else 0) + (1 if chunk[2] == "x" else 0)
        out.append(str(val))
    return "".join(out)

def main():
    p = argparse.ArgumentParser(description="Convert chmod octal <-> symbolic.")
    p.add_argument("mode")
    args = p.parse_args()
    print(octal_to_sym(args.mode) if args.mode.isdigit() else sym_to_octal(args.mode))

if __name__ == "__main__":
    main()
