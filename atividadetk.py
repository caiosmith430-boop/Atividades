import tkinter as tk
from tkinter import messagebox

def enviar_dados():
    nome = entrada_nome.get()
    sobrenome = entrada_sobrenome.get()
    idade = entrada_idade.get()
    cpf = entrada_CPF.get()
    endereco = entrada_endereco.get()
    email = entrada_email.get()
    telefone = entrada_telefone.get()


    informacoes = (
         f"Nome : {nome} {sobrenome}\n"
         f"Idade: {idade}\n"
         f"CPF: {cpf}\n"
         f"Endereço: {endereco}\n"
         f"Email: {email}\n"
         f"Telefone: {telefone}\n"

        
    )
    messagebox.showinfo("Sucesso!", informacoes)
    


#criacao da janela
janela = tk.Tk()
janela.title("Cadastro")
janela.geometry("400x600")

    #etiquetas e entradas
titulo_nome = tk.Label(janela, text="Nome:", font=("Arial", 18))
titulo_nome.pack(anchor="w", pady=(5,2))

entrada_nome = tk.Entry(janela, width=30, font=("Arial", 18))
entrada_nome.pack(anchor="w", padx=(40))

titulo_sobrenome = tk.Label(janela, text="Sobrenome:", font=("Arial", 18))
titulo_sobrenome.pack(anchor="w", pady=(5,2))

entrada_sobrenome = tk.Entry(janela, width=30, font=("Arial", 18))
entrada_sobrenome.pack(anchor="w", padx=(40))

titulo_idade = tk.Label(janela, text="Idade:", font=("Arial", 18))
titulo_idade.pack(anchor="w", pady=(5,2))

entrada_idade = tk.Entry(janela, width=30, font=("Arial", 18))
entrada_idade.pack(anchor="w", padx=(40))

titulo_CPF = tk.Label(janela, text="CPF:", font=("Arial", 18))
titulo_CPF.pack(anchor="w", pady=(5,2))

entrada_CPF = tk.Entry(janela, width=30, font=("Arial", 18))
entrada_CPF.pack(anchor="w", padx=(40))

titulo_endereco = tk.Label(janela, text="Endereço:", font=("Arial", 18))
titulo_endereco.pack(anchor="w", pady=(5,2))

entrada_endereco = tk.Entry(janela, width=30, font=("Arial", 18))
entrada_endereco.pack(anchor="w", padx=(40))

titulo_email = tk.Label(janela, text="E-mail:", font=("Arial", 18))
titulo_email.pack(anchor="w", pady=(5,2))

entrada_email = tk.Entry(janela, width=30, font=("Arial", 18))
entrada_email.pack(anchor="w", padx=(40))

titulo_telefone = tk.Label(janela, text="Telefone:", font=("Arial", 18))
titulo_telefone.pack(anchor="w", pady=(5,2))

entrada_telefone = tk.Entry(janela, width=30, font=("Arial", 18))
entrada_telefone.pack(anchor="w", padx=(40))


botao = tk.Button(janela, text="Salvar dados", font=("Arial", 18), command=enviar_dados)
botao.pack(side="bottom", padx=20)


janela.mainloop()

