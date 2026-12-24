import argparse
def main():
    p=argparse.ArgumentParser(); p.add_argument('l100', type=float); a=p.parse_args()
    print(f'{a.l100:g} L/100km = {235.214583 / a.l100:.3f} mpg')
if __name__=='__main__': main()
