import tkinter as tk

window = tk.Tk()
window.title("Simple Calculator")
window.geometry("300x400")
window.resizable(False, False)

expression = ""

def press(num):
    global expression
    expression += str(num)
    equation.set(expression)

def equalpress():
    global expression
    try:
        total = str(eval(expression))
        equation.set(total)
        expression = total
    except:
        equation.set("Error")
        expression = ""

def clear():
    global expression
    expression = ""
    equation.set("")

equation = tk.StringVar()

entry = tk.Entry(window, textvariable=equation, font=('Arial', 20), bd=10, insertwidth=2, width=14, borderwidth=4, relief='ridge', justify='right')
entry.grid(row=0, column=0, columnspan=4, padx=10, pady=20)

button_texts = [
    ('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('/', 1, 3),
    ('4', 2, 0), ('5', 2, 1), ('6', 2, 2), ('*', 2, 3),
    ('1', 3, 0), ('2', 3, 1), ('3', 3, 2), ('-', 3, 3),
    ('0', 4, 0), ('.', 4, 1), ('=', 4, 2), ('+', 4, 3),
    ('C', 5, 0)
]

for (text, row, col) in button_texts:
    if text == '=':
        btn = tk.Button(window, text=text, padx=20, pady=20, font=('Arial', 15), command=equalpress)
    elif text == 'C':
        btn = tk.Button(window, text=text, padx=138, pady=20, font=('Arial', 15), command=clear)
        btn.grid(row=row, column=col, columnspan=4)
        continue
    else:
        btn = tk.Button(window, text=text, padx=20, pady=20, font=('Arial', 15), command=lambda t=text: press(t))
    btn.grid(row=row, column=col)

window.mainloop()
