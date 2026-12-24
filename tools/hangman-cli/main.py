import random

WORDS = ["python", "terminal", "algorithm", "keyboard", "function", "variable", "network", "compiler", "database"]

def main():
    word = random.choice(WORDS)
    guessed = set()
    lives = 6
    while lives > 0:
        display = " ".join(ch if ch in guessed else "_" for ch in word)
        print(f"Word: {display} | Lives: {lives}")
        if all(ch in guessed for ch in word):
            print("You won!")
            return
        g = input("Letter: ").strip().lower()
        if len(g) != 1 or not g.isalpha():
            continue
        if g in guessed:
            print("Already guessed.")
            continue
        guessed.add(g)
        if g not in word:
            lives -= 1
    print(f"Game over! The word was: {word}")

if __name__ == "__main__":
    main()
