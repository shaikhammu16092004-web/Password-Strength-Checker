# Import required libraries
import tkinter as tk              # For GUI design
from tkinter import messagebox    # For popup warning messages
import re                         # For password pattern checking

# Function to check password strength
def check_password():

    # Get password entered by user
    password = entry.get()

    # If input box is empty
    if password == "":
        messagebox.showwarning("Warning", "Please enter a password!")
        return

    # Variable to store password score
    strength = 0

    # List to store improvement suggestions
    suggestions = []

    # ---------------- PASSWORD CHECKS ---------------- #

    # Check password length
    if len(password) >= 8:
        strength += 1
    else:
        suggestions.append("Use at least 8 characters")

    # Check uppercase letters (A-Z)
    if re.search(r"[A-Z]", password):
        strength += 1
    else:
        suggestions.append("Add uppercase letters")

    # Check lowercase letters (a-z)
    if re.search(r"[a-z]", password):
        strength += 1
    else:
        suggestions.append("Add lowercase letters")

    # Check numbers (0-9)
    if re.search(r"[0-9]", password):
        strength += 1
    else:
        suggestions.append("Add numbers")

    # Check special characters
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        strength += 1
    else:
        suggestions.append("Add special characters")

    # ---------------- STRENGTH RESULT ---------------- #

    # Create strength meter bar
    bar = "█" * strength + "░" * (5 - strength)

    # Show strength bar on screen
    result_label.config(text=f"Strength: [{bar}] ({strength}/5)")

    # Password strength conditions
    if strength == 5:
        result_label.config(
            fg="green",
            text=f"🔥 Very Strong Password [{bar}]"
        )

    elif strength >= 3:
        result_label.config(
            fg="orange",
            text=f"⚠️ Medium Password [{bar}]"
        )

    else:
        result_label.config(
            fg="red",
            text=f"❌ Weak Password [{bar}]"
        )

    # ---------------- SUGGESTIONS SECTION ---------------- #

    # Clear old suggestions
    suggestion_text.delete("1.0", tk.END)

    # Display new suggestions
    for s in suggestions:
        suggestion_text.insert(tk.END, "• " + s + "\n")


# ================= GUI DESIGN ================= #

# Create main application window
window = tk.Tk()

# Window title
window.title("Password Strength Checker")

# Window size
window.geometry("500x450")

# Background color (Dark theme)
window.config(bg="#0f0f0f")

# ---------------- TITLE ---------------- #

title = tk.Label(
    window,
    text="🔐 Password Strength Checker",
    font=("Arial", 16, "bold"),
    fg="cyan",
    bg="#0f0f0f"
)

title.pack(pady=15)

# ---------------- PASSWORD INPUT BOX ---------------- #

entry = tk.Entry(
    window,
    font=("Arial", 14),
    width=30,
    bg="#1c1c1c",
    fg="white",
    insertbackground="white"   # Cursor color
)

entry.pack(pady=10)

# ---------------- CHECK BUTTON ---------------- #

btn = tk.Button(
    window,
    text="Check Strength",
    command=check_password,    # Run function on click
    font=("Arial", 12, "bold"),
    bg="cyan",
    fg="black"
)

btn.pack(pady=10)

# ---------------- RESULT LABEL ---------------- #

result_label = tk.Label(
    window,
    text="Enter password to check",
    font=("Arial", 14),
    fg="white",
    bg="#0f0f0f"
)

result_label.pack(pady=15)

# ---------------- SUGGESTIONS TITLE ---------------- #

suggestion_label = tk.Label(
    window,
    text="Suggestions:",
    fg="white",
    bg="#0f0f0f",
    font=("Arial", 12, "bold")
)

suggestion_label.pack()

# ---------------- SUGGESTIONS BOX ---------------- #

suggestion_text = tk.Text(
    window,
    height=6,
    width=45,
    bg="#1c1c1c",
    fg="white"
)

suggestion_text.pack(pady=10)

# Run the GUI application

# ---------------- DEVELOPER CREDIT ---------------- #

developer_label = tk.Label(
    window,
    text="Developed by AMIR SHAIKH | ProDigy InfoTech Internship",
    font=("Arial", 9, "bold"),
    fg="cyan",
    bg="#0f0f0f"
)

developer_label.pack(side="bottom", pady=10)

window.mainloop()