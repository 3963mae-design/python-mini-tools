import random

def main():
    rolls = [random.randint(1, 20) for _ in range(5)]
    print(f"5d20: {rolls} -> Total: {sum(rolls)}")

if __name__ == "__main__":
    main()
