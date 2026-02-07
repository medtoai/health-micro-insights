# bmi_core.py
from dataclasses import dataclass

@dataclass
class BMIResult:
    bmi: float
    category: str
    interpretation: str
    healthy_weight_min: float
    healthy_weight_max: float

def calculate_bmi(weight_kg: float, height_cm: float) -> float:
    """Calculate BMI = kg / (m^2)."""
    if height_cm <= 0:
        raise ValueError("Height must be a positive number.")
    height_m = height_cm / 100.0
    return weight_kg / (height_m ** 2)

def who_adult_bmi_category(bmi: float) -> tuple[str, str]:
    """WHO adult BMI classification."""
    if bmi < 18.5:
        return "Underweight", "BMI is below the WHO healthy range."
    elif bmi < 25.0:
        return "Normal", "BMI is within the WHO healthy range."
    elif bmi < 30.0:
        return "Overweight", "BMI is above the WHO healthy range."
    elif bmi < 35.0:
        return "Obese (Class I)", "BMI indicates obesity class I (WHO)."
    elif bmi < 40.0:
        return "Obese (Class II)", "BMI indicates obesity class II (WHO)."
    else:
        return "Obese (Class III)", "BMI indicates obesity class III (WHO)."

def healthy_weight_range(height_cm: float, bmi_min: float = 18.5, bmi_max: float = 24.9) -> tuple[float, float]:
    """Return healthy weight range for given height based on BMI 18.5–24.9."""
    height_m = height_cm / 100.0
    w_min = bmi_min * (height_m ** 2)
    w_max = bmi_max * (height_m ** 2)
    return (w_min, w_max)

def analyze_bmi(weight_kg: float, height_cm: float) -> BMIResult:
    """Full analysis: BMI, WHO category, interpretation, healthy weight range."""
    # Basic input sanity checks (you can tune these)
    if not (2 <= weight_kg <= 400):
        raise ValueError("Weight must be between 2 and 400 kg.")
    if not (50 <= height_cm <= 250):
        raise ValueError("Height must be between 50 and 250 cm.")

    bmi = round(calculate_bmi(weight_kg, height_cm), 2)
    category, interpretation = who_adult_bmi_category(bmi)
    w_min, w_max = healthy_weight_range(height_cm)

    return BMIResult(
        bmi=bmi,
        category=category,
        interpretation=interpretation,
        healthy_weight_min=round(w_min, 1),
        healthy_weight_max=round(w_max, 1),
    )
