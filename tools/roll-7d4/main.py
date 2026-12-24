import random

def main():
    rolls = [random.randint(1, 4) for _ in range(7)]
    print(f"7d4: {rolls} -> Total: {sum(rolls)}")

if __name__ == "__main__":
    main()
