import argparse, random
def main():
    p=argparse.ArgumentParser(); p.add_argument('-n', type=int, default=5); a=p.parse_args()
    for _ in range(a.n): print(f'#{random.randint(0,0xFFFFFF):06x}')
if __name__=='__main__': main()
