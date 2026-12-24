import random

def main():
    rolls = [random.randint(1, 10) for _ in range(6)]
    print(f"6d10: {rolls} -> Total: {sum(rolls)}")

if __name__ == "__main__":
    main()
