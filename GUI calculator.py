
import tkinter as tk

# Main Window
root = tk.Tk()
root.title("My Calculator")
root.geometry("320x450")
root.configure(bg="#222222")
root.resizable(False, False)

# Display
entry = tk.Entry(
    root,
    font=("Arial", 24),
    justify="right",
    bg="white"
)
entry.pack(fill="x", padx=10, pady=20, ipady=10)

# Button Functions
def click(value):
    entry.insert(tk.END, value)

def clear():
    entry.delete(0, tk.END)

def calculate():
    try:
        result = eval(entry.get())
        entry.delete(0, tk.END)
        entry.insert(0, str(result))
    except:
        entry.delete(0, tk.END)
        entry.insert(0, "Error")

# Buttons
buttons = [
    ["7", "8", "9", "/"],
    ["4", "5", "6", "*"],
    ["1", "2", "3", "-"],
    ["0", ".", "=", "+"]
]

# Button Layout
for row in buttons:
    frame = tk.Frame(root, bg="#222222")
    frame.pack(expand=True, fill="both")

    for char in row:
        if char == "=":
            command = calculate
        else:
            command = lambda x=char: click(x)

        btn = tk.Button(
            frame,
            text=char,
            font=("Arial", 18),
            command=command,
            bg="#444444",
            fg="white"
        )
        btn.pack(side="left", expand=True, fill="both", padx=3, pady=3)

# Clear Button
clear_btn = tk.Button(
    root,
    text="CLEAR",
    font=("Arial", 16),
    command=clear,
    bg="red",
    fg="white"
)
clear_btn.pack(fill="x", padx=10, pady=10)

root.mainloop()
