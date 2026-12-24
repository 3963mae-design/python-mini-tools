import random

def main():
    rolls = [random.randint(1, 6) for _ in range(3)]
    print(f"3d6: {rolls} -> Total: {sum(rolls)}")

if __name__ == "__main__":
    main()
