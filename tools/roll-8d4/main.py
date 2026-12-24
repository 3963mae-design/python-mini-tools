import random

def main():
    rolls = [random.randint(1, 4) for _ in range(8)]
    print(f"8d4: {rolls} -> Total: {sum(rolls)}")

if __name__ == "__main__":
    main()
