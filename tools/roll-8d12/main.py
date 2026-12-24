import random

def main():
    rolls = [random.randint(1, 12) for _ in range(8)]
    print(f"8d12: {rolls} -> Total: {sum(rolls)}")

if __name__ == "__main__":
    main()
