import argparse

def main():
    p = argparse.ArgumentParser(description="Check if a positive integer is a happy number.")
    p.add_argument("n", type=int)
    args = p.parse_args()
    n = args.n
    seen=set(); cur=abs(n)
    while cur!=1 and cur not in seen:
        seen.add(cur); cur=sum(int(c)**2 for c in str(cur))
    print(f'{n}: happy={cur==1}')

if __name__ == "__main__":
    main()
