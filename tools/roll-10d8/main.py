import random

def main():
    rolls = [random.randint(1, 8) for _ in range(10)]
    print(f"10d8: {rolls} -> Total: {sum(rolls)}")

if __name__ == "__main__":
    main()
