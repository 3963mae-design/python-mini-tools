import argparse
def main():
    p=argparse.ArgumentParser(); p.add_argument('mpg', type=float); a=p.parse_args()
    print(f'{a.mpg:g} mpg = {235.214583 / a.mpg:.3f} L/100km')
if __name__=='__main__': main()
