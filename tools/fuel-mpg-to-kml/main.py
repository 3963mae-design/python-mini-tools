import argparse
def main():
    p=argparse.ArgumentParser(); p.add_argument('mpg', type=float); a=p.parse_args()
    print(f'{a.mpg:g} mpg = {a.mpg * 0.425144:.3f} km/L')
if __name__=='__main__': main()
