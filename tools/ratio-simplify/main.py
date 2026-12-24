import argparse, math
def main():
    p=argparse.ArgumentParser(); p.add_argument('a', type=int); p.add_argument('b', type=int); x=p.parse_args()
    g=math.gcd(x.a, x.b); print(f'{x.a//g}:{x.b//g}')
if __name__=='__main__': main()
