import argparse, random
def main():
    p=argparse.ArgumentParser(); p.add_argument('-n', type=int, default=3); a=p.parse_args()
    for _ in range(a.n): print(':'.join(['02'] + [f'{random.randint(0,255):02x}' for _ in range(5)]))
if __name__=='__main__': main()
