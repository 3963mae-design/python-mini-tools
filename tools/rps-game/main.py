import argparse, random

BEATS = {"rock": "scissors", "paper": "rock", "scissors": "paper"}

def main():
    p = argparse.ArgumentParser(description="Play Rock-Paper-Scissors.")
    p.add_argument("choice", choices=list(BEATS), nargs="?")
    args = p.parse_args()
    player = args.choice or input("Choose rock/paper/scissors: ").strip().lower()
    if player not in BEATS:
        raise SystemExit("Invalid choice.")
    cpu = random.choice(list(BEATS))
    print(f"You: {player} | CPU: {cpu}")
    if player == cpu:
        print("Draw!")
    elif BEATS[player] == cpu:
        print("You win!")
    else:
        print("You lose!")

if __name__ == "__main__":
    main()
