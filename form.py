import tkinter as tk
from tkinter import messagebox

def enviar_dados():
    nome = entrada_nome.get()

    messagebox.showinfo("Sucesso!", f"Nome Informado: {nome}")

#criacao da janela
janela = tk.Tk()
janela.title("Janela")
janela.geometry("400x300")

    #etiquetas e entradas
titulo_nome = tk.Label(janela, text="Nome:", font=("Arial", 18))
titulo_nome.pack(anchor="w", pady=(5,2))

entrada_nome = tk.Entry(janela, width=30, font=("Arial", 18))
entrada_nome.pack(anchor="w", padx=(40))

botao = tk.Button(janela, text="Salvar dados", font=("Arial, 18"), command=enviar_dados)
botao.pack(side="bottom", padx=20)


janela.mainloop()

