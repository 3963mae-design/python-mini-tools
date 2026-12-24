import argparse, random

SUITS = ["Spades", "Hearts", "Diamonds", "Clubs"]
RANKS = ["A", "2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K"]

def main():
    p = argparse.ArgumentParser(description="Draw cards from a shuffled 52-card deck.")
    p.add_argument("-n", "--draw", type=int, default=5)
    args = p.parse_args()
    deck = [f"{r} of {s}" for s in SUITS for r in RANKS]
    random.shuffle(deck)
    for card in deck[: max(0, min(52, args.draw))]:
        print(card)

if __name__ == "__main__":
    main()
