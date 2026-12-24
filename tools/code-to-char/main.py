import argparse
def main():
    p=argparse.ArgumentParser()
    p.add_argument('codes', type=int, nargs='+')
    a=p.parse_args()
    print(''.join(chr(c) for c in a.codes))
if __name__=='__main__': main()
