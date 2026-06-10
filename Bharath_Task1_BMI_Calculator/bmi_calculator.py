from __future__ import annotations

try:
    import tkinter as tk
    from tkinter import messagebox
except ModuleNotFoundError:
    tk = None
    messagebox = None


root = None
weight_entry = None
height_entry = None
result_value = None
result_category = None


def classify_bmi(bmi: float) -> tuple[str, str]:
    if bmi < 18.5:
        return "Underweight", "#2563eb"
    if bmi < 25:
        return "Normal weight", "#16a34a"
    if bmi < 30:
        return "Overweight", "#d97706"
    return "Obese", "#dc2626"


def calculate_bmi_value(weight_kg: float, height_cm: float) -> float:
    if weight_kg <= 0 or height_cm <= 0:
        raise ValueError("Weight and height must be greater than zero.")

    height_m = height_cm / 100
    return weight_kg / (height_m * height_m)


def calculate_bmi() -> None:
    try:
        weight = float(weight_entry.get())
        height_cm = float(height_entry.get())
        bmi = calculate_bmi_value(weight, height_cm)
    except ValueError:
        messagebox.showerror("Invalid input", "Please enter valid positive numbers for weight and height.")
        return

    category, color = classify_bmi(bmi)
    result_value.config(text=f"{bmi:.2f}")
    result_category.config(text=category, fg=color)


def clear_form() -> None:
    weight_entry.delete(0, tk.END)
    height_entry.delete(0, tk.END)
    result_value.config(text="--")
    result_category.config(text="Enter your details", fg="#475569")
    weight_entry.focus_set()


def create_app() -> tk.Tk:
    global root, weight_entry, height_entry, result_value, result_category

    if tk is None:
        raise RuntimeError("Tkinter is not available in this Python installation.")

    root = tk.Tk()
    root.title("BMI Calculator")
    root.geometry("430x430")
    root.resizable(False, False)
    root.configure(bg="#f8fafc")

    title = tk.Label(
        root,
        text="BMI Calculator",
        font=("Helvetica", 24, "bold"),
        bg="#f8fafc",
        fg="#0f172a",
    )
    title.pack(pady=(28, 8))

    subtitle = tk.Label(
        root,
        text="Calculate your Body Mass Index",
        font=("Helvetica", 12),
        bg="#f8fafc",
        fg="#475569",
    )
    subtitle.pack(pady=(0, 24))

    form = tk.Frame(root, bg="#f8fafc")
    form.pack(fill="x", padx=44)

    tk.Label(form, text="Weight (kg)", font=("Helvetica", 11, "bold"), bg="#f8fafc", fg="#1e293b").pack(
        anchor="w"
    )
    weight_entry = tk.Entry(form, font=("Helvetica", 14), relief="solid", borderwidth=1)
    weight_entry.pack(fill="x", pady=(6, 16), ipady=8)

    tk.Label(form, text="Height (cm)", font=("Helvetica", 11, "bold"), bg="#f8fafc", fg="#1e293b").pack(
        anchor="w"
    )
    height_entry = tk.Entry(form, font=("Helvetica", 14), relief="solid", borderwidth=1)
    height_entry.pack(fill="x", pady=(6, 20), ipady=8)

    button_row = tk.Frame(root, bg="#f8fafc")
    button_row.pack(pady=(0, 24))

    calculate_button = tk.Button(
        button_row,
        text="Calculate",
        command=calculate_bmi,
        font=("Helvetica", 12, "bold"),
        bg="#0f172a",
        fg="white",
        activebackground="#1e293b",
        activeforeground="white",
        relief="flat",
        padx=22,
        pady=10,
    )
    calculate_button.pack(side="left", padx=6)

    clear_button = tk.Button(
        button_row,
        text="Clear",
        command=clear_form,
        font=("Helvetica", 12),
        bg="#e2e8f0",
        fg="#0f172a",
        activebackground="#cbd5e1",
        relief="flat",
        padx=22,
        pady=10,
    )
    clear_button.pack(side="left", padx=6)

    result_box = tk.Frame(root, bg="#ffffff", highlightbackground="#cbd5e1", highlightthickness=1)
    result_box.pack(fill="x", padx=44, pady=(0, 20))

    tk.Label(result_box, text="Your BMI", font=("Helvetica", 11), bg="#ffffff", fg="#64748b").pack(
        pady=(16, 0)
    )
    result_value = tk.Label(result_box, text="--", font=("Helvetica", 28, "bold"), bg="#ffffff", fg="#0f172a")
    result_value.pack()
    result_category = tk.Label(
        result_box,
        text="Enter your details",
        font=("Helvetica", 13, "bold"),
        bg="#ffffff",
        fg="#475569",
    )
    result_category.pack(pady=(0, 16))

    weight_entry.focus_set()
    return root


def main() -> None:
    try:
        app = create_app()
        app.mainloop()
    except RuntimeError as exc:
        print(exc)


if __name__ == "__main__":
    main()
