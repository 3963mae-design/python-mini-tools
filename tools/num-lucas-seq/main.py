import argparse

def main():
    p = argparse.ArgumentParser(description="Print the first N Lucas numbers.")
    p.add_argument("n", type=int)
    args = p.parse_args()
    n = args.n
    a,b=2,1
    out=[]
    for _ in range(max(0,n)): out.append(a); a,b=b,a+b
    print(' '.join(map(str, out)))

if __name__ == "__main__":
    main()
