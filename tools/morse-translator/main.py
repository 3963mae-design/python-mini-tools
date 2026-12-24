import argparse, sys

MORSE = {
    "A": ".-", "B": "-...", "C": "-.-.", "D": "-..", "E": ".", "F": "..-.",
    "G": "--.", "H": "....", "I": "..", "J": ".---", "K": "-.-", "L": ".-..",
    "M": "--", "N": "-.", "O": "---", "P": ".--.", "Q": "--.-", "R": ".-.",
    "S": "...", "T": "-", "U": "..-", "V": "...-", "W": ".--", "X": "-..-",
    "Y": "-.--", "Z": "--..", "0": "-----", "1": ".----", "2": "..---",
    "3": "...--", "4": "....-", "5": ".....", "6": "-....", "7": "--...",
    "8": "---..", "9": "----.", " ": "/",
}
REV = {v: k for k, v in MORSE.items()}

def encode(text: str) -> str:
    return " ".join(MORSE.get(ch, ch) for ch in text.upper())

def decode(code: str) -> str:
    return "".join(REV.get(tok, tok) for tok in code.split())

def main():
    p = argparse.ArgumentParser(description="Morse code encoder/decoder.")
    p.add_argument("mode", choices=["encode", "decode"])
    p.add_argument("text", nargs="?", help="Input text (or stdin)")
    args = p.parse_args()
    text = (args.text if args.text is not None else sys.stdin.read()).strip()
    print(encode(text) if args.mode == "encode" else decode(text))

if __name__ == "__main__":
    main()
