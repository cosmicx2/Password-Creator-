import tkinter as tk
import random, string




def generate_password():
    chars = "".join([
        string.ascii_uppercase if opts["UPPERCASE LETTERS"].get() else "",
        string.ascii_lowercase if opts["LOWERCASE LETTERS"].get() else "",
        string.digits if opts["NUMBERS"].get() else "",
        string.punctuation if opts["SPECIAL SYMBOLS"].get() else ""
    ])
    result_var.set("".join(random.choice(chars) for _ in range(length_var.get())) if chars else "ERR:// NO_PARAMETERS_SELECTED")

root = tk.Tk()
root.title("Password Creator by cosmicx2")
root.geometry("550x450")
root.configure(bg="#000000")

RED, BG = "#ff003c", "#000000"
F_TEXT, F_TITLE = ("Consolas", 12, "bold"), ("Consolas", 18, "bold")

tk.Label(root, text="[ PASSWORD GENERATOR by cosmicx2 ]", bg=BG, fg=RED, font=F_TITLE).pack(pady=15)

tk.Label(root, text="> SELECT LENGTH:", bg=BG, fg=RED, font=F_TEXT).pack()
length_var = tk.IntVar(value=16)
tk.Scale(
    root, from_=4, to_=64, orient="horizontal", variable=length_var,
    bg=BG, fg=RED, font=F_TEXT, length=320, width=12, sliderlength=24,
    troughcolor="#1a0005", activebackground="#ff3366",
    highlightthickness=1, highlightbackground=RED, bd=0
).pack(pady=8)

opts = {k: tk.BooleanVar(value=True) for k in ["UPPERCASE LETTERS", "LOWERCASE LETTERS", "NUMBERS", "SPECIAL SYMBOLS"]}
frame = tk.Frame(root, bg=BG)
frame.pack(pady=10)

for idx, (label, var) in enumerate(opts.items()):
    tk.Checkbutton(
        frame, text=label, variable=var, bg=BG, fg=RED, font=F_TEXT,
        selectcolor=BG, activebackground=BG, activeforeground=RED, bd=0
    ).grid(row=idx // 2, column=idx % 2, sticky="w", padx=15, pady=4)

tk.Button(
    root, text="[ CREATE PASSWORD ]", command=generate_password,
    bg="#110000", fg=RED, activebackground=RED, activeforeground=BG,
    font=F_TITLE, relief="ridge", borderwidth=2
).pack(pady=20)

result_var = tk.StringVar(value="AWAITING_INPUT...")
tk.Entry(
    root, textvariable=result_var, bg=BG, fg=RED, font=("Consolas", 16, "bold"),
    justify="center", insertbackground=RED, relief="solid", highlightthickness=1, highlightbackground=RED
).pack(fill="x", padx=40, pady=5)

root.mainloop()
