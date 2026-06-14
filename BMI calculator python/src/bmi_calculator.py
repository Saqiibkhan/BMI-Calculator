"""Modern BMI Calculator application with Tkinter.

This app allows users to enter height in centimeters and weight in kilograms,
calculate BMI, classify the result, and provide simple health guidance.
"""

import tkinter as tk
from tkinter import messagebox, ttk


def calculate_bmi(height_cm: float, weight_kg: float) -> float:
    """Calculate BMI using the metric formula and round to two decimals."""
    if height_cm <= 0 or weight_kg <= 0:
        raise ValueError("Height and weight must be greater than zero.")

    bmi = weight_kg / ((height_cm / 100) ** 2)
    return round(bmi, 2)


def classify_bmi(bmi_value: float) -> str:
    """Return the BMI category based on standard medical ranges."""
    if bmi_value < 18.5:
        return "Underweight"
    if bmi_value < 25:
        return "Normal"
    if bmi_value < 30:
        return "Overweight"
    return "Obese"


def get_health_recommendation(bmi_value: float) -> str:
    """Return simple and helpful health guidance for the user."""
    category = classify_bmi(bmi_value)

    recommendations = {
        "Underweight": "Aim to include balanced meals with protein, healthy fats, and whole grains. Consider consulting a healthcare professional if this is persistent.",
        "Normal": "Keep up the healthy habit. Maintain regular activity and a balanced diet for long-term wellness.",
        "Overweight": "Try increasing daily movement and choosing more nutrient-dense foods. Small, consistent changes can help improve overall health.",
        "Obese": "Focus on gradual lifestyle changes such as regular exercise, portion control, and support from a healthcare professional if needed.",
    }
    return recommendations.get(category, "Keep monitoring your health and consult a professional if needed.")


class BMIApp(tk.Tk):
    """Main Tkinter window for the BMI calculator."""

    def __init__(self) -> None:
        super().__init__()
        self.title("BMI Calculator")
        self.geometry("900x620")
        self.minsize(860, 580)
        self.configure(bg="#0f172a")

        self._build_ui()

    def _build_ui(self) -> None:
        """Create the modern interface and widgets."""
        main_frame = tk.Frame(self, bg="#0f172a")
        main_frame.pack(fill="both", expand=True, padx=18, pady=18)

        # Header panel
        header = tk.Frame(main_frame, bg="#111827", bd=0, highlightthickness=0)
        header.pack(fill="x", pady=18)

        title = tk.Label(
            header,
            text="BMI Calculator",
            font=("Segoe UI", 24, "bold"),
            fg="#eff6ff",
            bg="#111827",
            pady=18,
        )
        title.pack()

        subtitle = tk.Label(
            header,
            text="Enter your height and weight to calculate your BMI and health category.",
            font=("Segoe UI", 11),
            fg="#cbd5e1",
            bg="#111827",
            pady=18,
        )
        subtitle.pack()

        content = tk.Frame(main_frame, bg="#111827", bd=0)
        content.pack(fill="both", expand=True)

        left_panel = tk.Frame(content, bg="#111827")
        left_panel.pack(side="left", fill="both", expand=True, padx=18, pady=18)

        card = tk.Frame(left_panel, bg="#1f2937", bd=1, relief="flat")
        card.pack(fill="both", expand=True, padx=0, pady=0)

        tk.Label(
            card,
            text="Your details",
            font=("Segoe UI", 16, "bold"),
            fg="#f8fafc",
            bg="#1f2937",
            anchor="w",
            pady=18,
        ).pack(anchor="w", padx=18)

        entry_frame = tk.Frame(card, bg="#1f2937")
        entry_frame.pack(fill="x", padx=18, pady=8)

        tk.Label(entry_frame, text="Height (cm)", font=("Segoe UI", 11, "bold"), fg="#e5eefb", bg="#1f2937").pack(anchor="w")
        self.height_var = tk.StringVar(value="")
        self.height_entry = ttk.Entry(entry_frame, textvariable=self.height_var, width=28, font=("Segoe UI", 12))
        self.height_entry.pack(fill="x", pady=(4, 12))

        tk.Label(entry_frame, text="Weight (kg)", font=("Segoe UI", 11, "bold"), fg="#e5eefb", bg="#1f2937").pack(anchor="w")
        self.weight_var = tk.StringVar(value="")
        self.weight_entry = ttk.Entry(entry_frame, textvariable=self.weight_var, width=28, font=("Segoe UI", 12))
        self.weight_entry.pack(fill="x", pady=(4, 6))

        button_frame = tk.Frame(card, bg="#1f2937")
        button_frame.pack(fill="x", padx=18, pady=16)

        self.calculate_button = tk.Button(
            button_frame,
            text="Calculate BMI",
            command=self.calculate,
            bg="#38bdf8",
            fg="#082f49",
            activebackground="#7dd3fc",
            relief="flat",
            bd=0,
            padx=18,
            pady=10,
            font=("Segoe UI", 11, "bold"),
            cursor="hand2",
        )
        self.calculate_button.pack(side="left", padx=10)

        self.reset_button = tk.Button(
            button_frame,
            text="Reset",
            command=self.reset,
            bg="#475569",
            fg="#f8fafc",
            activebackground="#64748b",
            relief="flat",
            bd=0,
            padx=18,
            pady=10,
            font=("Segoe UI", 11, "bold"),
            cursor="hand2",
        )
        self.reset_button.pack(side="left")

        info_note = tk.Label(
            card,
            text="Tip: Use valid numbers greater than 0 for accurate results.",
            justify="left",
            fg="#bfdbfe",
            bg="#1f2937",
            font=("Segoe UI", 10),
            wraplength=340,
            pady=10,
        )
        info_note.pack(anchor="w", padx=18, pady=18)

        # Results panel
        right_panel = tk.Frame(content, bg="#111827")
        right_panel.pack(side="right", fill="both", expand=True, padx=18, pady=18)

        result_card = tk.Frame(right_panel, bg="#172554", bd=1, relief="flat")
        result_card.pack(fill="both", expand=True)

        tk.Label(
            result_card,
            text="Results",
            font=("Segoe UI", 16, "bold"),
            fg="#eff6ff",
            bg="#172554",
            anchor="w",
            pady=18,
        ).pack(anchor="w", padx=18)

        self.bmi_value_label = tk.Label(
            result_card,
            text="BMI: --",
            font=("Segoe UI", 20, "bold"),
            fg="#38bdf8",
            bg="#172554",
            anchor="w",
            pady=8,
        )
        self.bmi_value_label.pack(anchor="w", padx=18)

        self.category_label = tk.Label(
            result_card,
            text="Category: Waiting for input",
            font=("Segoe UI", 13, "bold"),
            fg="#f8fafc",
            bg="#172554",
            anchor="w",
            pady=4,
        )
        self.category_label.pack(anchor="w", padx=18)

        self.recommendation_box = tk.Text(
            result_card,
            height=10,
            width=42,
            bg="#111827",
            fg="#e2e8f0",
            relief="flat",
            padx=12,
            pady=12,
            wrap="word",
            font=("Segoe UI", 10),
        )
        self.recommendation_box.pack(fill="both", expand=True, padx=18, pady=18)
        self.recommendation_box.insert("1.0", "Your health guidance will appear here after you calculate your BMI.")
        self.recommendation_box.config(state="disabled")

        # Health range guide
        guide_card = tk.Frame(right_panel, bg="#1f2937", bd=1, relief="flat")
        guide_card.pack(fill="x", pady=14)

        tk.Label(
            guide_card,
            text="BMI Categories",
            font=("Segoe UI", 13, "bold"),
            fg="#eff6ff",
            bg="#1f2937",
            anchor="w",
            pady=12,
        ).pack(anchor="w", padx=14)

        for label, value in (
            ("Underweight", "< 18.5"),
            ("Normal", "18.5 - 24.9"),
            ("Overweight", "25.0 - 29.9"),
            ("Obese", "30.0+"),
        ):
            row = tk.Frame(guide_card, bg="#1f2937")
            row.pack(fill="x", padx=14, pady=2)
            tk.Label(row, text=label, fg="#bfdbfe", bg="#1f2937", font=("Segoe UI", 10, "bold"), width=14, anchor="w").pack(side="left")
            tk.Label(row, text=value, fg="#e2e8f0", bg="#1f2937", font=("Segoe UI", 10), anchor="w").pack(side="left")

    def calculate(self) -> None:
        """Validate input and calculate BMI to update the UI."""
        try:
            height = float(self.height_var.get().strip())
            weight = float(self.weight_var.get().strip())

            if height <= 0 or weight <= 0:
                raise ValueError("Height and weight must be greater than zero.")

            bmi_value = calculate_bmi(height, weight)
            category = classify_bmi(bmi_value)
            recommendation = get_health_recommendation(bmi_value)

            self.bmi_value_label.config(text=f"BMI: {bmi_value}")
            self.category_label.config(text=f"Category: {category}")

            self.recommendation_box.config(state="normal")
            self.recommendation_box.delete("1.0", tk.END)
            self.recommendation_box.insert("1.0", f"BMI: {bmi_value}\n\nCategory: {category}\n\n{recommendation}")
            self.recommendation_box.config(state="disabled")

        except ValueError as exc:
            messagebox.showerror("Invalid input", f"Please enter valid numbers greater than 0.\n\n{exc}")

    def reset(self) -> None:
        """Clear all fields and restore the default result view."""
        self.height_var.set("")
        self.weight_var.set("")
        self.bmi_value_label.config(text="BMI: --")
        self.category_label.config(text="Category: Waiting for input")
        self.recommendation_box.config(state="normal")
        self.recommendation_box.delete("1.0", tk.END)
        self.recommendation_box.insert("1.0", "Your health guidance will appear here after you calculate your BMI.")
        self.recommendation_box.config(state="disabled")


def main() -> None:
    """Launch the application."""
    app = BMIApp()
    app.mainloop()


if __name__ == "__main__":
    main()
