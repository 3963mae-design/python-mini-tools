import argparse
def main():
    p=argparse.ArgumentParser(); p.add_argument('kml', type=float); a=p.parse_args()
    print(f'{a.kml:g} km/L = {a.kml / 0.425144:.3f} mpg')
if __name__=='__main__': main()
