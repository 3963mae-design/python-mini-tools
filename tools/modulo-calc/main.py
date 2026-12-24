import argparse
def main():
    p=argparse.ArgumentParser(); p.add_argument('a', type=int); p.add_argument('b', type=int); x=p.parse_args()
    q, r = divmod(x.a, x.b); print(f'quotient={q} remainder={r}')
if __name__=='__main__': main()
