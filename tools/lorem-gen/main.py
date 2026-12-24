import argparse, random

WORDS = [
    "lorem", "ipsum", "dolor", "sit", "amet", "consectetur", "adipiscing", "elit",
    "sed", "do", "eiusmod", "tempor", "incididunt", "ut", "labore", "et", "dolore",
    "magna", "aliqua", "enim", "ad", "minim", "veniam", "quis", "nostrud",
    "exercitation", "ullamco", "laboris", "nisi", "aliquip", "ex", "ea", "commodo",
]

def sentence() -> str:
    n = random.randint(6, 14)
    return " ".join(random.choice(WORDS) for _ in range(n)).capitalize() + "."

def main():
    p = argparse.ArgumentParser(description="Lorem Ipsum generator.")
    p.add_argument("-p", "--paragraphs", type=int, default=1)
    p.add_argument("-s", "--sentences", type=int, default=4)
    args = p.parse_args()
    paras = [" ".join(sentence() for _ in range(args.sentences)) for _ in range(args.paragraphs)]
    print("\n\n".join(paras))

if __name__ == "__main__":
    main()
