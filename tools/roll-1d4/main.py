import random

def main():
    rolls = [random.randint(1, 4) for _ in range(1)]
    print(f"1d4: {rolls} -> Total: {sum(rolls)}")

if __name__ == "__main__":
    main()
