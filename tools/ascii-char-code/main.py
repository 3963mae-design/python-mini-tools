import argparse, sys
def main():
    p=argparse.ArgumentParser()
    p.add_argument('text', nargs='?')
    a=p.parse_args()
    s=a.text if a.text is not None else sys.stdin.read()
    for c in s: print(f'{c!r}: ord={ord(c)} hex=0x{ord(c):x}')
if __name__=='__main__': main()
