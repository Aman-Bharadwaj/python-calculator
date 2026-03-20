import tkinter as tk

# ---------- Functions ----------
def click(value):
    entry.insert(tk.END, value)

def clear():
    entry.delete(0, tk.END)

def calculate():
    try:
        result = eval(entry.get())
        entry.delete(0, tk.END)
        entry.insert(0, result)
    except ZeroDivisionError:
        entry.delete(0, tk.END)
        entry.insert(0, "Error: ÷0")
    except:
        entry.delete(0, tk.END)
        entry.insert(0, "Error")


# ---------- Main Window ----------
root = tk.Tk()
root.title("Calculator")
root.geometry("300x400")

# ---------- Entry ----------
entry = tk.Entry(root, font=("Arial", 20), bd=5, relief=tk.RIDGE, justify="right")
entry.pack(fill=tk.BOTH, ipadx=8, pady=10, padx=10)

# ---------- Buttons ----------
buttons = [
    ['7', '8', '9', '/'],
    ['4', '5', '6', '*'],
    ['1', '2', '3', '-'],
    ['0', '.', '=', '+']
]

frame = tk.Frame(root)
frame.pack()

for row in buttons:
    row_frame = tk.Frame(frame)
    row_frame.pack(expand=True, fill="both")
    
    for btn in row:
        if btn == "=":
            action = calculate
        else:
            action = lambda x=btn: click(x)

        tk.Button(
            row_frame,
            text=btn,
            font=("Arial", 16),
            command=action
        ).pack(side="left", expand=True, fill="both")

# Clear button
tk.Button(root, text="Clear", font=("Arial", 14), command=clear).pack(fill="both", padx=10, pady=5)

root.mainloop()