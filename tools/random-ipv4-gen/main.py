import argparse, random
def main():
    p=argparse.ArgumentParser(); p.add_argument('-n', type=int, default=5); a=p.parse_args()
    for _ in range(a.n): print('.'.join(str(random.randint(1,254)) for _ in range(4)))
if __name__=='__main__': main()
