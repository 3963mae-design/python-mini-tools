import random

def main():
    rolls = [random.randint(1, 100) for _ in range(6)]
    print(f"6d100: {rolls} -> Total: {sum(rolls)}")

if __name__ == "__main__":
    main()
