import random

def main():
    rolls = [random.randint(1, 20) for _ in range(2)]
    print(f"2d20: {rolls} -> Total: {sum(rolls)}")

if __name__ == "__main__":
    main()
