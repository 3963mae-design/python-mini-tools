import random

def main():
    rolls = [random.randint(1, 8) for _ in range(3)]
    print(f"3d8: {rolls} -> Total: {sum(rolls)}")

if __name__ == "__main__":
    main()
