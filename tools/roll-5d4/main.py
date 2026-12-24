import random

def main():
    rolls = [random.randint(1, 4) for _ in range(5)]
    print(f"5d4: {rolls} -> Total: {sum(rolls)}")

if __name__ == "__main__":
    main()
