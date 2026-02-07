# gui_micro_insights.py
import tkinter as tk
from tkinter import ttk, messagebox

# Reuse existing logic from your modules
from bmi_core import analyze_bmi
from sleep_insight_cli import analyze_sleep
from water_intake_cli import analyze_water_intake


def parse_float(value: str, field_name: str) -> float:
    value = value.strip().replace(",", ".")
    if not value:
        raise ValueError(f"{field_name} cannot be empty.")
    try:
        return float(value)
    except ValueError:
        raise ValueError(f"{field_name} must be a valid number.")


class MicroInsightsApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Health Micro-Insights (WHO-based)")
        self.geometry("640x520")
        self.resizable(False, False)

        style = ttk.Style(self)
        # Use default theme; if your Windows theme looks odd, uncomment:
        # style.theme_use("clam")

        header = ttk.Label(
            self,
            text="Health Micro-Insights",
            font=("Segoe UI", 18, "bold")
        )
        header.pack(pady=(14, 4))

        sub = ttk.Label(
            self,
            text="Educational only — not medical advice",
            font=("Segoe UI", 10)
        )
        sub.pack(pady=(0, 10))

        self.notebook = ttk.Notebook(self)
        self.notebook.pack(padx=14, pady=10, fill="both", expand=True)

        self._build_bmi_tab()
        self._build_sleep_tab()
        self._build_water_tab()

        footer = ttk.Label(
            self,
            text="Tip: Use dot or comma for decimals (e.g., 70.5 or 70,5).",
            font=("Segoe UI", 9)
        )
        footer.pack(pady=(0, 10))

    # ---------------- BMI TAB ----------------
    def _build_bmi_tab(self):
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text="BMI (WHO Adult)")

        frame = ttk.LabelFrame(tab, text="Inputs")
        frame.pack(padx=12, pady=12, fill="x")

        ttk.Label(frame, text="Height (cm):").grid(row=0, column=0, sticky="w", padx=10, pady=8)
        self.bmi_height = ttk.Entry(frame, width=18)
        self.bmi_height.grid(row=0, column=1, sticky="w", padx=10, pady=8)

        ttk.Label(frame, text="Weight (kg):").grid(row=1, column=0, sticky="w", padx=10, pady=8)
        self.bmi_weight = ttk.Entry(frame, width=18)
        self.bmi_weight.grid(row=1, column=1, sticky="w", padx=10, pady=8)

        btns = ttk.Frame(tab)
        btns.pack(padx=12, pady=(0, 8), fill="x")

        ttk.Button(btns, text="Calculate", command=self._on_bmi_calculate).pack(side="left")
        ttk.Button(btns, text="Clear", command=self._on_bmi_clear).pack(side="left", padx=8)

        out = ttk.LabelFrame(tab, text="Result")
        out.pack(padx=12, pady=12, fill="both", expand=True)

        self.bmi_result = tk.Text(out, height=12, wrap="word")
        self.bmi_result.pack(padx=10, pady=10, fill="both", expand=True)
        self.bmi_result.configure(state="disabled")

    def _on_bmi_calculate(self):
        try:
            h = parse_float(self.bmi_height.get(), "Height")
            w = parse_float(self.bmi_weight.get(), "Weight")
            result = analyze_bmi(weight_kg=w, height_cm=h)

            text = (
                f"BMI: {result.bmi}\n"
                f"Category (WHO): {result.category}\n"
                f"Interpretation: {result.interpretation}\n\n"
                f"Healthy weight range (BMI 18.5–24.9): "
                f"{result.healthy_weight_min}–{result.healthy_weight_max} kg\n"
            )
            self._set_text(self.bmi_result, text)

        except Exception as e:
            messagebox.showerror("Error", str(e))

    def _on_bmi_clear(self):
        self.bmi_height.delete(0, "end")
        self.bmi_weight.delete(0, "end")
        self._set_text(self.bmi_result, "")

    # ---------------- SLEEP TAB ----------------
    def _build_sleep_tab(self):
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text="Sleep")

        frame = ttk.LabelFrame(tab, text="Inputs")
        frame.pack(padx=12, pady=12, fill="x")

        ttk.Label(frame, text="Sleep hours (last night):").grid(row=0, column=0, sticky="w", padx=10, pady=8)
        self.sleep_hours = ttk.Entry(frame, width=18)
        self.sleep_hours.grid(row=0, column=1, sticky="w", padx=10, pady=8)

        btns = ttk.Frame(tab)
        btns.pack(padx=12, pady=(0, 8), fill="x")

        ttk.Button(btns, text="Analyze", command=self._on_sleep_analyze).pack(side="left")
        ttk.Button(btns, text="Clear", command=self._on_sleep_clear).pack(side="left", padx=8)

        out = ttk.LabelFrame(tab, text="Result")
        out.pack(padx=12, pady=12, fill="both", expand=True)

        self.sleep_result = tk.Text(out, height=12, wrap="word")
        self.sleep_result.pack(padx=10, pady=10, fill="both", expand=True)
        self.sleep_result.configure(state="disabled")

    def _on_sleep_analyze(self):
        try:
            hours = parse_float(self.sleep_hours.get(), "Sleep hours")
            insight = analyze_sleep(hours)

            tips = "\n".join([f"- {t}" for t in insight.tips])
            text = (
                f"Sleep: {insight.hours:.1f} hours\n"
                f"Category: {insight.category}\n\n"
                f"Summary:\n{insight.message}\n\n"
                f"Quick tips:\n{tips}\n"
            )
            self._set_text(self.sleep_result, text)

        except Exception as e:
            messagebox.showerror("Error", str(e))

    def _on_sleep_clear(self):
        self.sleep_hours.delete(0, "end")
        self._set_text(self.sleep_result, "")

    # ---------------- WATER TAB ----------------
    def _build_water_tab(self):
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text="Water")

        frame = ttk.LabelFrame(tab, text="Inputs")
        frame.pack(padx=12, pady=12, fill="x")

        ttk.Label(frame, text="Weight (kg):").grid(row=0, column=0, sticky="w", padx=10, pady=8)
        self.water_weight = ttk.Entry(frame, width=18)
        self.water_weight.grid(row=0, column=1, sticky="w", padx=10, pady=8)

        btns = ttk.Frame(tab)
        btns.pack(padx=12, pady=(0, 8), fill="x")

        ttk.Button(btns, text="Estimate", command=self._on_water_estimate).pack(side="left")
        ttk.Button(btns, text="Clear", command=self._on_water_clear).pack(side="left", padx=8)

        out = ttk.LabelFrame(tab, text="Result")
        out.pack(padx=12, pady=12, fill="both", expand=True)

        self.water_result = tk.Text(out, height=12, wrap="word")
        self.water_result.pack(padx=10, pady=10, fill="both", expand=True)
        self.water_result.configure(state="disabled")

    def _on_water_estimate(self):
        try:
            w = parse_float(self.water_weight.get(), "Weight")
            insight = analyze_water_intake(w)

            tips = "\n".join([f"- {t}" for t in insight.tips])
            text = (
                f"Weight: {insight.weight_kg:.1f} kg\n"
                f"Estimated daily water need: {insight.liters} liters\n\n"
                f"Summary:\n{insight.message}\n\n"
                f"Quick tips:\n{tips}\n"
            )
            self._set_text(self.water_result, text)

        except Exception as e:
            messagebox.showerror("Error", str(e))

    def _on_water_clear(self):
        self.water_weight.delete(0, "end")
        self._set_text(self.water_result, "")

    # ---------------- Helpers ----------------
    @staticmethod
    def _set_text(widget: tk.Text, text: str):
        widget.configure(state="normal")
        widget.delete("1.0", "end")
        widget.insert("1.0", text)
        widget.configure(state="disabled")


if __name__ == "__main__":
    app = MicroInsightsApp()
    app.mainloop()
