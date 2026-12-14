import os
import mysql.connector

def limpar():
    os.system('cls' if os.name == 'nt' else 'clear')

conexao = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="Gr_Dados"
)

def atualiza(coluna, valor, id_usuario):
    mycursor = conexao.cursor()
    sql = f"UPDATE usuarios SET {coluna} = %s WHERE id_usuario = %s"
    mycursor.execute(sql, (valor, id_usuario))
    conexao.commit()

def listar_usuarios(dados):
    print("\n" + "=" * 105)
    print(" LISTA DE DADOS".center(105))
    print("=" * 105)
    print(
        f"{'ID':<5}"
        f"{'NOME':<20}"
        f"{'EMAIL':<30}"
        f"{'TELEFONE':<15}"
        f"{'NASCIMENTO':<12}"
        f"{'CIDADE':<15}"
    )
    print("=" * 105)

    for usuario in dados:
        print(
            f"{usuario[0]:<5}"
            f"{usuario[1]:<20}"
            f"{usuario[2]:<30}"
            f"{usuario[3]:<15}"
            f"{str(usuario[4]):<12}"
            f"{usuario[5]:<15}"
        )
    print("=" * 105)

while True:
    limpar()
    print("GERENCIAMENTO DE DADOS")
    print("\t[1] CADASTRAR NOVOS REGISTROS")
    print("\t[2] LISTAR REGISTROS")
    print("\t[3] ALTERAR REGISTROS")
    print("\t[4] EXCLUIR REGISTROS")

    opcao = int(input("Opção: "))

    match opcao:
        case 1:
            limpar()         
            nome = input("Nome: ")
            email = input("Email: ")
            telefone = input("Telefone: ")
            data_nascimento = input("Data nascimento (aaaa-mm-dd): ")
            cidade = input("Cidade: ")

            bd = conexao.cursor()
            sql = "INSERT INTO usuarios(nome, email, telefone, data_nascimento, cidade) VALUES(%s, %s, %s, %s, %s)" 
            valores = (nome, email, telefone, data_nascimento, cidade)
            bd.execute(sql, valores)
            conexao.commit()

            input("Usuário cadastrado. ENTER para continuar...")

        case 2:
            limpar()
            bd = conexao.cursor()
            sql = "SELECT * FROM usuarios"             
            bd.execute(sql)
            usuarios = bd.fetchall()
            listar_usuarios(usuarios)            
            input("ENTER para continuar...")

        case 3:
            limpar()
            nome = input("Digite o nome do Usuário para buscar: ")
            bd = conexao.cursor()
            sql = "SELECT * FROM usuarios WHERE nome LIKE %s"             
            t = (f"%{nome}%",)
            bd.execute(sql, t)
            usuarios = bd.fetchall()

            if usuarios:
                listar_usuarios(usuarios)
                id_usuario = int(input("Informe o ID do usuário que deseja alterar: "))  

                while True:      
                    op = str(input("Qual a coluna deseja alterar? (NOME, EMAIL, TELEFONE, NASCIMENTO, CIDADE): ")).strip().upper()

                    if op == 'NOME':
                        novo_valor = input("Novo Nome: ")
                        atualiza('nome', novo_valor, id_usuario)
                        break

                    elif op == 'EMAIL':
                        novo_valor = input("Novo Email: ")
                        atualiza('email', novo_valor, id_usuario)
                        break

                    elif op == 'TELEFONE':
                        novo_valor = input("Novo Telefone: ")
                        atualiza('telefone', novo_valor, id_usuario)
                        break

                    elif op == 'NASCIMENTO':
                        novo_valor = input("Nova Data de Nascimento (aaaa-mm-dd): ")
                        atualiza('data_nascimento', novo_valor, id_usuario) 
                        break

                    elif op == 'CIDADE':
                        novo_valor = input("Nova Cidade: ")
                        atualiza('cidade', novo_valor, id_usuario) 
                        break

                    else:
                        print("Opção Inválida!")
                
                input("Registro atualizado. ENTER para continuar...")
            else:
                input("Usuário não encontrado. ENTER para voltar...")

        case 4:
            limpar()
            nome = input("Digite o nome do Usuário para buscar: ")
            bd = conexao.cursor()
            sql = "SELECT * FROM usuarios WHERE nome LIKE %s"             
            t = (f"%{nome}%",)
            bd.execute(sql, t)
            usuarios = bd.fetchall()

            if usuarios:
                listar_usuarios(usuarios)
                id_usuario = int(input("Informe o ID do usuário para excluir: ")) 
                
                mycursor = conexao.cursor()
                sql = "DELETE FROM usuarios WHERE id_usuario = %s"
                mycursor.execute(sql, (id_usuario,))
                conexao.commit()
                
                input("Usuário excluído com sucesso. ENTER para continuar...")
            else:
                input("Usuário não encontrado. ENTER para voltar...")