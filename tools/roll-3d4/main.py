import random

def main():
    rolls = [random.randint(1, 4) for _ in range(3)]
    print(f"3d4: {rolls} -> Total: {sum(rolls)}")

if __name__ == "__main__":
    main()
