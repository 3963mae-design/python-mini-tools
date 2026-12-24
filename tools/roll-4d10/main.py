import random

def main():
    rolls = [random.randint(1, 10) for _ in range(4)]
    print(f"4d10: {rolls} -> Total: {sum(rolls)}")

if __name__ == "__main__":
    main()
