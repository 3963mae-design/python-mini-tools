import argparse
def main():
    p=argparse.ArgumentParser(); p.add_argument('percent', type=float); p.add_argument('value', type=float); a=p.parse_args()
    print(f'{a.percent:g}% of {a.value:g} = {a.percent * a.value / 100:.6g}')
if __name__=='__main__': main()
