import random

def main():
    rolls = [random.randint(1, 6) for _ in range(6)]
    print(f"6d6: {rolls} -> Total: {sum(rolls)}")

if __name__ == "__main__":
    main()
