from __future__ import annotations

import secrets
import string

try:
    import tkinter as tk
    from tkinter import messagebox
except ModuleNotFoundError:
    tk = None
    messagebox = None


root = None
length_var = None
password_var = None
lowercase_var = None
uppercase_var = None
numbers_var = None
symbols_var = None
strength_label = None


def evaluate_strength(password: str) -> tuple[str, str]:
    score = 0
    score += len(password) >= 12
    score += any(char.islower() for char in password)
    score += any(char.isupper() for char in password)
    score += any(char.isdigit() for char in password)
    score += any(char in string.punctuation for char in password)

    if score <= 2:
        return "Weak", "#dc2626"
    if score <= 4:
        return "Medium", "#d97706"
    return "Strong", "#16a34a"


def build_password(length: int, selected_sets: list[str]) -> str:
    if length < 4 or length > 64:
        raise ValueError("Choose a length between 4 and 64.")
    if not selected_sets:
        raise ValueError("Select at least one character type.")
    if length < len(selected_sets):
        raise ValueError("Password length must be at least the number of selected character types.")

    password_chars = [secrets.choice(char_set) for char_set in selected_sets]
    all_chars = "".join(selected_sets)
    password_chars.extend(secrets.choice(all_chars) for _ in range(length - len(password_chars)))
    secrets.SystemRandom().shuffle(password_chars)
    return "".join(password_chars)


def get_selected_sets() -> list[str]:
    selected_sets = []
    if lowercase_var.get():
        selected_sets.append(string.ascii_lowercase)
    if uppercase_var.get():
        selected_sets.append(string.ascii_uppercase)
    if numbers_var.get():
        selected_sets.append(string.digits)
    if symbols_var.get():
        selected_sets.append("!@#$%^&*()-_=+[]{};:,.?/|")
    return selected_sets


def generate_password() -> None:
    try:
        length = int(length_var.get())
        password = build_password(length, get_selected_sets())
    except ValueError as exc:
        messagebox.showerror("Invalid password options", str(exc))
        return

    strength, color = evaluate_strength(password)
    password_var.set(password)
    strength_label.config(text=f"Strength: {strength}", fg=color)


def copy_password() -> None:
    password = password_var.get()
    if not password:
        messagebox.showinfo("Nothing to copy", "Generate a password first.")
        return
    root.clipboard_clear()
    root.clipboard_append(password)
    messagebox.showinfo("Copied", "Password copied to clipboard.")


def create_app() -> tk.Tk:
    global root, length_var, password_var, lowercase_var, uppercase_var
    global numbers_var, symbols_var, strength_label

    if tk is None:
        raise RuntimeError("Tkinter is not available in this Python installation.")

    root = tk.Tk()
    root.title("Random Password Generator")
    root.geometry("500x500")
    root.resizable(False, False)
    root.configure(bg="#f8fafc")

    length_var = tk.StringVar(value="16")
    password_var = tk.StringVar()
    lowercase_var = tk.BooleanVar(value=True)
    uppercase_var = tk.BooleanVar(value=True)
    numbers_var = tk.BooleanVar(value=True)
    symbols_var = tk.BooleanVar(value=True)

    tk.Label(
        root,
        text="Password Generator",
        font=("Helvetica", 24, "bold"),
        bg="#f8fafc",
        fg="#0f172a",
    ).pack(pady=(28, 8))

    tk.Label(
        root,
        text="Create secure random passwords",
        font=("Helvetica", 12),
        bg="#f8fafc",
        fg="#475569",
    ).pack(pady=(0, 24))

    container = tk.Frame(root, bg="#f8fafc")
    container.pack(fill="x", padx=44)

    tk.Label(container, text="Password length", font=("Helvetica", 11, "bold"), bg="#f8fafc", fg="#1e293b").pack(
        anchor="w"
    )
    length_entry = tk.Entry(container, textvariable=length_var, font=("Helvetica", 14), relief="solid", borderwidth=1)
    length_entry.pack(fill="x", pady=(6, 18), ipady=8)

    options_frame = tk.LabelFrame(
        container,
        text="Character options",
        font=("Helvetica", 11, "bold"),
        bg="#f8fafc",
        fg="#1e293b",
        padx=12,
        pady=10,
    )
    options_frame.pack(fill="x", pady=(0, 20))

    for label, variable in [
        ("Lowercase letters", lowercase_var),
        ("Uppercase letters", uppercase_var),
        ("Numbers", numbers_var),
        ("Symbols", symbols_var),
    ]:
        tk.Checkbutton(
            options_frame,
            text=label,
            variable=variable,
            font=("Helvetica", 11),
            bg="#f8fafc",
            fg="#1e293b",
            activebackground="#f8fafc",
            anchor="w",
        ).pack(fill="x", pady=2)

    tk.Button(
        root,
        text="Generate Password",
        command=generate_password,
        font=("Helvetica", 12, "bold"),
        bg="#0f172a",
        fg="white",
        activebackground="#1e293b",
        activeforeground="white",
        relief="flat",
        padx=24,
        pady=10,
    ).pack(pady=(0, 18))

    output_frame = tk.Frame(root, bg="#ffffff", highlightbackground="#cbd5e1", highlightthickness=1)
    output_frame.pack(fill="x", padx=44)

    output_entry = tk.Entry(
        output_frame,
        textvariable=password_var,
        font=("Menlo", 13),
        readonlybackground="#ffffff",
        fg="#0f172a",
        relief="flat",
        state="readonly",
    )
    output_entry.pack(fill="x", padx=14, pady=(14, 8), ipady=8)

    strength_label = tk.Label(
        output_frame,
        text="Strength: --",
        font=("Helvetica", 11, "bold"),
        bg="#ffffff",
        fg="#64748b",
    )
    strength_label.pack(pady=(0, 10))

    tk.Button(
        output_frame,
        text="Copy",
        command=copy_password,
        font=("Helvetica", 11, "bold"),
        bg="#e2e8f0",
        fg="#0f172a",
        activebackground="#cbd5e1",
        relief="flat",
        padx=20,
        pady=8,
    ).pack(pady=(0, 14))

    length_entry.focus_set()
    return root


def main() -> None:
    try:
        app = create_app()
        app.mainloop()
    except RuntimeError as exc:
        print(exc)


if __name__ == "__main__":
    main()
