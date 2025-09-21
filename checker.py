import re
import math
import tkinter as tk
from tkinter import messagebox

# Function to calculate entropy (strength of randomness)
def calculate_entropy(password: str) -> float:
    pool = 0
    if re.search(r"[a-z]", password):
        pool += 26
    if re.search(r"[A-Z]", password):
        pool += 26
    if re.search(r"\d", password):
        pool += 10
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        pool += 32

    if pool == 0:
        return 0

    entropy = len(password) * math.log2(pool)
    return round(entropy, 2)


# Function to check password strength
def check_password_strength(password: str) -> tuple[str, str]:
    length = len(password)
    entropy = calculate_entropy(password)

    if length < 6:
        return (f"Weak ❌ (Too short) | Entropy: {entropy} bits", "red")
    elif entropy < 28:
        return (f"Weak ❌ | Entropy: {entropy} bits", "red")
    elif 28 <= entropy < 50:
        return (f"Moderate ⚠️ | Entropy: {entropy} bits", "orange")
    else:
        return (f"Strong ✅ | Entropy: {entropy} bits", "green")


# Suggestion function
def suggest_improvements(password: str) -> list:
    suggestions = []
    if not re.search(r"[a-z]", password):
        suggestions.append("Add lowercase letters")
    if not re.search(r"[A-Z]", password):
        suggestions.append("Add uppercase letters")
    if not re.search(r"\d", password):
        suggestions.append("Add numbers")
    if not re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        suggestions.append("Add special characters")
    if len(password) < 10:
        suggestions.append("Make it at least 10 characters long")
    return suggestions


# GUI Function
def check_password():
    pwd = entry.get()
    if not pwd:
        messagebox.showwarning("Input Error", "Please enter a password!")
        return

    result, color = check_password_strength(pwd)
    result_label.config(text=result, fg=color)

    improvements = suggest_improvements(pwd)
    suggestion_box.delete("1.0", tk.END)
    if improvements:
        suggestion_box.insert(tk.END, "Suggestions to improve:\n\n")
        for s in improvements:
            suggestion_box.insert(tk.END, f"✔ {s}\n")
    else:
        suggestion_box.insert(tk.END, "✅ Your password is very strong!")


# Main Window
root = tk.Tk()
root.title("🔐 Password Strength Checker")
root.geometry("500x400")
root.config(bg="#f5f5f5")

# Title
title_label = tk.Label(root, text="Password Strength Checker", font=("Arial", 16, "bold"), bg="#f5f5f5")
title_label.pack(pady=10)

# Entry box
entry = tk.Entry(root, width=30, font=("Arial", 14), show="*")
entry.pack(pady=10)

# Button
check_button = tk.Button(root, text="Check Strength", font=("Arial", 12, "bold"), command=check_password, bg="#007acc", fg="white", padx=10, pady=5)
check_button.pack(pady=10)

# Result label
result_label = tk.Label(root, text="", font=("Arial", 12, "bold"), bg="#f5f5f5")
result_label.pack(pady=10)

# Suggestions box
suggestion_box = tk.Text(root, width=50, height=10, font=("Arial", 11))
suggestion_box.pack(pady=10)

# Run the GUI
root.mainloop()
