import random

def main():
    rolls = [random.randint(1, 12) for _ in range(7)]
    print(f"7d12: {rolls} -> Total: {sum(rolls)}")

if __name__ == "__main__":
    main()
