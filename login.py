import tkinter as tk
from tkinter import ttk, messagebox

janela = tk.Tk()
janela.title("Sistema de Formulário")
janela.geometry("400x400")
janela.configure(bg="#000000")

titulo = tk.Label(
            janela,
            text="LOGIN PY",
            font=('Arial', 20, 'bold'),
            bg="#00FC08"
)
titulo.pack(pady=15)

frame = tk.LabelFrame(
    janela,
    text="Autenticação",
    font=('Arial', 12, 'bold'),
    padx=15,
    pady=15
)
frame.pack(fill="x",padx=20, pady=10)

usuario = tk.StringVar()
senha = tk.StringVar()

label_user = tk.Label(frame, text="User:", font=("Arial", 18, 'bold'))
label_user.pack(anchor="w", pady=(0,2))

entry_user = tk.Entry(frame, textvariable= usuario, font=("Arial", 18))
entry_user.pack(fill="x", pady=(0,15))

label_pass = tk.Label(frame, text="Pass:", font=("Arial", 18, 'bold'))
label_pass.pack(anchor="w", pady=(0,2))

entry_pass = tk.Entry(frame, textvariable= senha, show= "*", font=("Arial", 18))
entry_pass.pack(fill="x", pady=(0,10))

def realizar_login():
 if usuario.get() == "caio" and senha.get() == "123":
    messagebox.showinfo("Sucesso", "Login Concluido!")



btn_login = tk.Button(
    frame,
    text="LOGIN",
    font=('Arial', 10, 'bold'),
    bg="#00FC08",
    fg="black",
    relief="flat",
    command=realizar_login)

btn_login.pack(fill="x", pady=5)


janela.mainloop()
