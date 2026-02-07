# water_intake_cli.py
from dataclasses import dataclass

@dataclass
class WaterInsight:
    weight_kg: float
    liters: float
    message: str
    tips: list[str]

def analyze_water_intake(weight_kg: float) -> WaterInsight:
    """
    Simple daily water intake estimation.
    Common practical rule: ~30–35 ml per kg body weight.
    Educational only.
    """
    if not (10 <= weight_kg <= 300):
        raise ValueError("Weight must be between 10 and 300 kg.")

    liters = round(weight_kg * 0.033, 2)  # ~33 ml/kg

    message = (
        f"Estimated daily water need is about {liters} liters. "
        "This is a general guideline and may vary with activity, climate, and health."
    )

    tips = [
        "Spread water intake evenly throughout the day.",
        "Increase intake during exercise or hot weather.",
        "Check urine color: pale yellow usually indicates adequate hydration.",
    ]

    return WaterInsight(
        weight_kg=weight_kg,
        liters=liters,
        message=message,
        tips=tips,
    )

def read_float(prompt: str) -> float:
    while True:
        raw = input(prompt).strip().replace(",", ".")
        try:
            return float(raw)
        except ValueError:
            print("❌ Please enter a valid number (e.g., 70.5).")

def main():
    print("HEALTH MICRO-INSIGHTS — DAILY WATER INTAKE")
    print("-----------------------------------------")
    print("Educational only — not medical advice.\n")

    weight_kg = read_float("Your weight (kg): ")

    try:
        insight = analyze_water_intake(weight_kg)
    except ValueError as e:
        print(f"\n❌ Input error: {e}")
        return

    print("\n✅ Insight Result")
    print(f"Weight: {insight.weight_kg:.1f} kg")
    print(f"Estimated daily water need: {insight.liters} liters\n")

    print("Quick tips:")
    for i, tip in enumerate(insight.tips, start=1):
        print(f"  {i}. {tip}")

    print("\nNote: Individual needs may vary.")

if __name__ == "__main__":
    main()
