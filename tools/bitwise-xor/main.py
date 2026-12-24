import argparse
def main():
    p=argparse.ArgumentParser(); p.add_argument('a', type=int); p.add_argument('b', type=int); x=p.parse_args()
    r=x.a ^ x.b; print(f'{r} (0x{r:x}, {r:b})')
if __name__=='__main__': main()
