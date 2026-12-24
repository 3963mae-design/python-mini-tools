import random

def main():
    rolls = [random.randint(1, 6) for _ in range(10)]
    print(f"10d6: {rolls} -> Total: {sum(rolls)}")

if __name__ == "__main__":
    main()
