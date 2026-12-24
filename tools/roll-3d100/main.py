import random

def main():
    rolls = [random.randint(1, 100) for _ in range(3)]
    print(f"3d100: {rolls} -> Total: {sum(rolls)}")

if __name__ == "__main__":
    main()
