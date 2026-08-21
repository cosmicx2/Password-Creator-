import os, random, string
import tkinter as tk
from tkinter import filedialog, messagebox

save_dir = None

def generate_password():
    chars = "".join([
        string.ascii_uppercase if opts["UPPERCASE LETTERS"].get() else "",
        string.ascii_lowercase if opts["LOWERCASE LETTERS"].get() else "",
        string.digits if opts["NUMBERS"].get() else "",
        string.punctuation if opts["SPECIAL SYMBOLS"].get() else ""
    ])
    result_var.set("".join(random.choice(chars) for _ in range(length_var.get())) if chars else "ERR:// NO_PARAMETERS_SELECTED")

def save_password():
    global save_dir
    pwd = result_var.get()
    account = account_var.get().strip()
    if not pwd or "ERR://" in pwd or pwd == "AWAITING_INPUT...":
        messagebox.showerror("ERROR", "NO VALID PASSWORD TO SAVE")
        return
    if not account:
        messagebox.showerror("ERROR", "PLEASE ENTER AN ACCOUNT NAME")
        return
    if not save_dir:
        messagebox.showinfo("SETUP", "You need to make a folder first to put the saved password in")
        save_dir = filedialog.askdirectory(title="SELECT OR CREATE SAVE FOLDER")
        if not save_dir:
            return
    path = os.path.join(save_dir, "passwords.txt")
    with open(path, "a") as f:
        f.write(f"Account: {account}\nPassword: {pwd}\n\n")
    messagebox.showinfo("SAVED", f"UPDATED FILE:\n{path}")

root = tk.Tk()
root.title("Password Creator by cosmicx2")
root.geometry("550x550")
root.configure(bg="#000000")

RED, BG = "#ff003c", "#000000"
F_TEXT, F_TITLE = ("Consolas", 12, "bold"), ("Consolas", 18, "bold")

tk.Label(root, text="[ PASSWORD GENERATOR by cosmicx2 ]", bg=BG, fg=RED, font=F_TITLE).pack(pady=12)

tk.Label(root, text="> FOR WHAT ACCOUNT YOU WANT THIS PASSWORD FOR", bg=BG, fg=RED, font=F_TEXT).pack()
account_var = tk.StringVar()
tk.Entry(root, textvariable=account_var, bg=BG, fg=RED, font=F_TEXT, justify="center", insertbackground=RED, relief="solid", highlightthickness=1, highlightbackground=RED).pack(fill="x", padx=100, pady=4)

tk.Label(root, text="> SELECT LENGTH:", bg=BG, fg=RED, font=F_TEXT).pack(pady=(6, 0))
length_var = tk.IntVar(value=16)
tk.Scale(root, from_=4, to_=64, orient="horizontal", variable=length_var, bg=BG, fg=RED, font=F_TEXT, length=320, width=12, sliderlength=24, troughcolor="#1a0005", activebackground="#ff3366", highlightthickness=1, highlightbackground=RED, bd=0).pack(pady=4)

opts = {k: tk.BooleanVar(value=True) for k in ["UPPERCASE LETTERS", "LOWERCASE LETTERS", "NUMBERS", "SPECIAL SYMBOLS"]}
frame = tk.Frame(root, bg=BG)
frame.pack(pady=6)

for idx, (label, var) in enumerate(opts.items()):
    tk.Checkbutton(frame, text=label, variable=var, bg=BG, fg=RED, font=F_TEXT, selectcolor=BG, activebackground=BG, activeforeground=RED, bd=0).grid(row=idx // 2, column=idx % 2, sticky="w", padx=15, pady=2)

btn_frame = tk.Frame(root, bg=BG)
btn_frame.pack(pady=10)

tk.Button(btn_frame, text="[ CREATE PASSWORD ]", command=generate_password, bg="#110000", fg=RED, activebackground=RED, activeforeground=BG, font=F_TEXT, relief="ridge", borderwidth=2).pack(side="left", padx=5)
tk.Button(btn_frame, text="[ SAVE PASSWORD ]", command=save_password, bg="#110000", fg=RED, activebackground=RED, activeforeground=BG, font=F_TEXT, relief="ridge", borderwidth=2).pack(side="left", padx=5)

result_var = tk.StringVar(value="AWAITING_INPUT...")
tk.Entry(root, textvariable=result_var, bg=BG, fg=RED, font=("Consolas", 16, "bold"), justify="center", insertbackground=RED, relief="solid", highlightthickness=1, highlightbackground=RED).pack(fill="x", padx=40, pady=5)

root.mainloop()