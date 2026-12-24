import random

def main():
    rolls = [random.randint(1, 12) for _ in range(5)]
    print(f"5d12: {rolls} -> Total: {sum(rolls)}")

if __name__ == "__main__":
    main()
