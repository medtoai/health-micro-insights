# sleep_insight_cli.py
from dataclasses import dataclass

@dataclass
class SleepInsight:
    hours: float
    category: str
    message: str
    tips: list[str]

def analyze_sleep(hours: float) -> SleepInsight:
    """
    Simple, educational sleep insight for adults (general guidance).
    Not medical advice.
    """
    if not (0 <= hours <= 24):
        raise ValueError("Sleep hours must be between 0 and 24.")

    # General adult guidance (commonly cited: 7–9 hours)
    if hours < 5:
        category = "Very Low"
        message = "Your sleep duration is very low. This level is commonly linked with reduced alertness and recovery."
        tips = [
            "Try a consistent bedtime/wake time for 7 days.",
            "Avoid caffeine 6–8 hours before bedtime.",
            "Reduce bright screens 60 minutes before sleep.",
        ]
    elif hours < 7:
        category = "Low"
        message = "You are below the typical adult range (often 7–9 hours). You may feel more fatigue or reduced focus."
        tips = [
            "Shift bedtime earlier by 15–30 minutes for a few nights.",
            "Keep the bedroom cool, dark, and quiet.",
            "If you wake up often, avoid heavy meals late at night.",
        ]
    elif hours <= 9:
        category = "Recommended Range"
        message = "Great — this is within the commonly recommended adult sleep range (often 7–9 hours)."
        tips = [
            "Keep your schedule consistent even on weekends.",
            "Get daylight exposure in the morning if possible.",
            "If you still feel tired, track quality (snoring, awakenings, stress).",
        ]
    elif hours <= 11:
        category = "High"
        message = "Your sleep duration is on the higher side. If you feel refreshed, it may be fine; if not, consider sleep quality or other factors."
        tips = [
            "Check for poor sleep quality (frequent awakenings, snoring).",
            "Try a stable wake-up time and see if duration normalizes.",
            "If daytime sleepiness persists, consider discussing it with a clinician.",
        ]
    else:
        category = "Very High"
        message = "Very long sleep duration can sometimes be associated with low-quality sleep or other issues. If this is frequent, it may be worth checking."
        tips = [
            "Keep a 1-week sleep log (bedtime, wake time, naps).",
            "Assess lifestyle factors (stress, depression, inactivity).",
            "If this is persistent with fatigue, consider medical evaluation.",
        ]

    return SleepInsight(hours=hours, category=category, message=message, tips=tips)

def read_float(prompt: str) -> float:
    while True:
        raw = input(prompt).strip().replace(",", ".")
        try:
            return float(raw)
        except ValueError:
            print("❌ Please enter a valid number (e.g., 7.5).")

def main():
    print("HEALTH MICRO-INSIGHTS — SLEEP DURATION (CLI)")
    print("------------------------------------------")
    print("Educational only — not medical advice.\n")

    hours = read_float("How many hours did you sleep last night? ")

    try:
        insight = analyze_sleep(hours)
    except ValueError as e:
        print(f"\n❌ Input error: {e}")
        return

    print("\n✅ Insight Result")
    print(f"Sleep: {insight.hours:.1f} hours")
    print(f"Category: {insight.category}")
    print(f"Summary: {insight.message}\n")

    print("Quick tips:")
    for i, tip in enumerate(insight.tips, start=1):
        print(f"  {i}. {tip}")

    print("\nNote: If sleep problems are frequent or severe, consider professional evaluation.")

if __name__ == "__main__":
    main()
