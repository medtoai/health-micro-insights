# bmi_cli.py
from bmi_core import analyze_bmi

def read_float(prompt: str) -> float:
    while True:
        raw = input(prompt).strip().replace(",", ".")
        try:
            return float(raw)
        except ValueError:
            print("❌ Please enter a valid number (e.g., 70.5).")

def main():
    print("WHO Adult BMI Calculator")
    print("------------------------")

    height_cm = read_float("Height (cm): ")
    weight_kg = read_float("Weight (kg): ")

    try:
        result = analyze_bmi(weight_kg=weight_kg, height_cm=height_cm)
    except ValueError as e:
        print(f"❌ Input error: {e}")
        return

    print("\n✅ Result")
    print(f"BMI: {result.bmi}")
    print(f"Category (WHO): {result.category}")
    print(f"Interpretation: {result.interpretation}")
    print(f"Healthy weight range (BMI 18.5–24.9): {result.healthy_weight_min}–{result.healthy_weight_max} kg")

if __name__ == "__main__":
    main()
