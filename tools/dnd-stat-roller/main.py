import random

def roll_stat() -> tuple[list[int], int]:
    dice = sorted([random.randint(1, 6) for _ in range(4)], reverse=True)
    return dice, sum(dice[:3])

def main():
    abilities = ["STR", "DEX", "CON", "INT", "WIS", "CHA"]
    for ab in abilities:
        dice, score = roll_stat()
        mod = (score - 10) // 2
        print(f"{ab}: {score:2d} ({mod:+d})  dice={dice}")

if __name__ == "__main__":
    main()
