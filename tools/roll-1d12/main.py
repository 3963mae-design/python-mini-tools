import random

def main():
    rolls = [random.randint(1, 12) for _ in range(1)]
    print(f"1d12: {rolls} -> Total: {sum(rolls)}")

if __name__ == "__main__":
    main()
