import argparse

def main():
    p = argparse.ArgumentParser(description="BMI calculator (metric).")
    p.add_argument("weight_kg", type=float)
    p.add_argument("height_cm", type=float)
    args = p.parse_args()
    h = args.height_cm / 100.0
    bmi = args.weight_kg / (h * h)
    cat = "Underweight" if bmi < 18.5 else "Normal" if bmi < 25 else "Overweight" if bmi < 30 else "Obese"
    print(f"BMI: {bmi:.1f} ({cat})")

if __name__ == "__main__":
    main()
