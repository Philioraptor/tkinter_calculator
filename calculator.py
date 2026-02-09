import tkinter as tk

# -------------------------
# Main Window
# -------------------------
root = tk.Tk()
root.title("Calculator")
root.geometry("300x400")
root.resizable(False, False)

# -------------------------
# Display Frame
# -------------------------
display_frame = tk.Frame(root, height=100)
display_frame.pack(fill="both")

display = tk.Entry(
    display_frame,
    font=("Arial", 24),
    borderwidth=5,
    relief="ridge",
    justify="right"
)
display.pack(padx=10, pady=20, fill="both")

# -------------------------
# Button Frame
# -------------------------
button_frame = tk.Frame(root)
button_frame.pack(fill="both", expand=True)

# -------------------------
# Button Click Function
# -------------------------
def button_click(value):
    display.insert(tk.END, value)

# -------------------------
# Buttons Layout
# -------------------------
buttons = [
    ('7', 0, 0), ('8', 0, 1), ('9', 0, 2), ('+', 0, 3),
    ('4', 1, 0), ('5', 1, 1), ('6', 1, 2), ('-', 1, 3),
    ('1', 2, 0), ('2', 2, 1), ('3', 2, 2), ('*', 2, 3),
    ('0', 3, 0), ('.', 3, 1), ('=', 3, 2), ('/', 3, 3),
]

# -------------------------
# Create Buttons
# -------------------------
for (text, row, col) in buttons:
    btn = tk.Button(
        button_frame,
        text=text,
        font=("Arial", 18),
        command=lambda t=text: button_click(t)
    )
    btn.grid(row=row, column=col, sticky="nsew", padx=2, pady=2)

# -------------------------
# Make Grid Responsive
# -------------------------
for i in range(4):
    button_frame.columnconfigure(i, weight=1)
    button_frame.rowconfigure(i, weight=1)

# -------------------------
# Run App
# -------------------------
root.mainloop()
