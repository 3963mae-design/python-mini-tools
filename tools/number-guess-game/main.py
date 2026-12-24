import argparse, random

def main():
    p = argparse.ArgumentParser(description="Guess the secret number game.")
    p.add_argument("--max", type=int, default=100, help="Maximum secret number")
    args = p.parse_args()
    secret = random.randint(1, args.max)
    attempts = 0
    print(f"Guess a number between 1 and {args.max}!")
    while True:
        raw = input("Your guess: ").strip()
        if not raw.isdigit():
            print("Enter a valid integer.")
            continue
        guess = int(raw)
        attempts += 1
        if guess < secret:
            print("Too low!")
        elif guess > secret:
            print("Too high!")
        else:
            print(f"Correct in {attempts} attempts!")
            break

if __name__ == "__main__":
    main()
