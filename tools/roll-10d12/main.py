import random

def main():
    rolls = [random.randint(1, 12) for _ in range(10)]
    print(f"10d12: {rolls} -> Total: {sum(rolls)}")

if __name__ == "__main__":
    main()
