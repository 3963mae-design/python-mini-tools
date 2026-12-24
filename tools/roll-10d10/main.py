import random

def main():
    rolls = [random.randint(1, 10) for _ in range(10)]
    print(f"10d10: {rolls} -> Total: {sum(rolls)}")

if __name__ == "__main__":
    main()
