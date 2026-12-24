import random

def main():
    rolls = [random.randint(1, 100) for _ in range(1)]
    print(f"1d100: {rolls} -> Total: {sum(rolls)}")

if __name__ == "__main__":
    main()
