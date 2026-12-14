import sqlite3
import tkinter as tk
from tkinter import ttk, messagebox
import banco
import tkinter as tk
from tkinter import ttk, messagebox



def conectar():
    return sqlite3.connect("supermercado.db")

def criar_tabela():
    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS produtos(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            codigo TEXT UNIQUE NOT NULL,
            nome TEXT NOT NULL,
            categoria TEXT,
            preco REAL NOT NULL,
            quantidade INTEGER NOT NULL
        )
    """)
    conexao.commit()
    conexao.close() 

def cadastrar_produto(codigo, nome, categoria, preco, quantidade):
    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("""
        INSERT INTO produtos
        (codigo, nome, categoria, preco, quantidade)
        VALUES (?, ?, ?, ?, ?)""" ,(codigo, nome, categoria, preco, quantidade))
    conexao.commit()
    conexao.close()

def listar_produtos():
    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("""
        SELECT * FROM produtos ORDER BY nome
    """)  

    produtos = cursor.fetchall()
    conexao.close()
    return produtos  

def excluir_produto(id_produto):
    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("DELETE FROM produtos WHERE id = ?", (id_produto,))
    conexao.commit()
    conexao.close()

def atualizar_produto(id_produto, codigo, nome, categoria, preco, quantidade):
    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("""
                   UPDATE produtos
                   SET  codigo = ?, nome = ?, categoria = ?,
                   preco = ?, quantidade = ?
                   WHERE id = ?
    """, (codigo, nome, categoria, preco, quantidade, id_produto))
    conexao.commit()
    conexao.close()

    #criando o banco de dados
banco.criar_tabela()
#criando a janela principal
janela = tk.Tk()
janela.title("Sistema de Supermercado")
janela.geometry("1000x600")
janela.configure(bg="#d9d9d9")
#TÍTILO DA JANELA
titulo = tk.Label(
            janela,
            text="Gerenciamento de produtos",
            font=('Arial', 20, 'bold'),
            bg="#d9d9d9"
)
titulo.pack(pady=15)
#FRAME DO FORMULARIO
frame = tk.LabelFrame(
    janela,
    text="Dados do Produto",
    font=('Arial', 12, 'bold'),
    padx=10,
    pady=10
)
frame.pack(fill="x",padx=20)

#VARIÁVEIS
codigo = tk.StringVar()
nome = tk.StringVar()
categoria = tk.StringVar()
preco = tk.StringVar()
quantidade = tk.StringVar()
pesquisa = tk.StringVar()

#campos
campos = [
    ("Código", codigo),
    ("Nome", nome),
    ("Categoria", categoria),
    ("Preço", preco),
    ("Quantidade", quantidade)
]
for i,(texto, variavel) in enumerate(campos):
    tk.Label(frame, text=texto).grid(
        row=0, column=i, padx=5, pady=5
    )
    tk.Entry(
        frame,
        textvariable=variavel,
        width=16).grid(row=1, column=i, padx=5, pady=5)
    #TABELA
frame_tabela = tk.Frame(janela)
frame_tabela.pack(fill="both", expand=True, padx=20, pady=15)

colunas = (
    "ID", "Código", "Nome", "Categoria", "Preço", "Quantidade"
)
tabela = ttk.Treeview(
    frame_tabela,
    columns=colunas,
    show="headings"
)
for coluna in colunas:
    tabela.heading(coluna, text=coluna)
    tabela.column(coluna, width=120, anchor="center")
tabela.pack(fill="both",expand=True)

#-------------CRIAÇÃO DE FUNÇÕES
#Função de Limpar o Formulário
def limpa():
    codigo.set("")
    nome.set("")
    categoria.set("")
    preco.set("")
    quantidade.set("")

#Função Atualizar tabela
def atualizar(filtro=""):
    for item in tabela.get_children():
        tabela.delete(item)
    for produto in banco.listar_produtos():
        if(filtro.lower()) in str(produto[1]).lower():
            tabela.insert("", "end", values=produto)

#FUNÇÃO DE CADASTRO
def cadastrar():
    try:
        if not codigo.get().strip() or not nome.get().strip():
            messagebox.showwarning("Atenção", "Preencha o código e o nome!")
            return
        valor = float(preco.get().replace(",", "."))
        qtd = int(quantidade.get())

        if valor < 0 or qtd < 0:
            raise ValueError
        banco.cadastrar_produto(
            codigo.get(),
            nome.get(),
            categoria.get(),
            valor,
            qtd
        )

        messagebox.showinfo("Sucesso", "Produto Cadastrado")
        limpa()
        atualizar()

    except ValueError:
        messagebox.showerror("Erro", "Informe preço e quantidade válidos")
    except Exception as erro:
        messagebox.showerror("Erro", str(erro))  

#Função de EXcluir
def excluir():
    selecionado = tabela.selection()

    if not selecionado:
        messagebox.showwarning("Atenção", "Selecione um produto")
        return
    produto = tabela.item(selecionado[0])["values"]

    confirmar = messagebox.askyesno("Confirmar", "Deseja Excluir o produto?")
    if confirmar:
        banco.excluir_produto(produto[0])
        atualizar()
        limpa()   

#FUNÇÃO DE EDITAR PRODUTO
def selecionar(event):
    selecionado = tabela.selection()

    if selecionado:
        produto = tabela.item(selecionado[0])["values"]
        codigo.set(produto[1])
        nome.set(produto[2])
        categoria.set(produto[3])
        preco.set(str(produto[4]))
        quantidade.set(str(produto[5]))

def editar():
    selecionado = tabela.selection()

    if not selecionado:
        messagebox.showwarning("Atenção", "Selecione um produto")
        return
    try:
        produto = tabela.item(selecionado[0])["values"]
        valor = float(preco.get().replace("," , "."))
        qtd = int(quantidade.get()) 

        if valor < 0 or qtd < 0:
            raise ValueError
        banco.atualizar_produto(
            produto[0],
            codigo.get(),
            nome.get(),
            categoria.get(),
            valor,
            qtd
        )    

        messagebox.showinfo("Sucesso", "Produto Atualizado")
        limpa()
        atualizar()

    except ValueError:
        messagebox.showerror("Erro", "Preço ou quantidade inválidos!")
    except Exception as erro:
        messagebox.showerror("Erro", str(erro))   

        
#BOTÕES
frame_botoes = tk.Frame(janela, bg = "#d9d9d9")
frame_botoes.pack(pady=20)

tk.Button(
    frame_botoes,
    text="Cadastrar Produtos",
    font=('Arial', 15, 'bold'),
    width=15,
    bg = "#0cec2a",
    fg='black',
    command=cadastrar
).grid(row=0, column=0, padx=5)

tk.Button(
    frame_botoes,
    text="Excluir Produto",
    font=('Arial', 15, 'bold'),
    width=15,
    bg = "#f80404",
    fg='black',
    command=excluir
).grid(row=0, column=1, padx=5)

tk.Button(
    frame_botoes,
    text="Editar Produto",
    font=('Arial', 15, 'bold'),
    width=15,
    bg = "#ffee00",
    fg='black',
    command=editar
).grid(row=0, column=2, padx=5)

tabela.bind("<<TreeviewSelect>>", selecionar)
atualizar()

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