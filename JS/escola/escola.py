import os
import mysql.connector

def limpar():
    os.system('cls' if os.name == 'nt' else 'clear')

conexao = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="escola"
)

def atualiza(coluna, nome, id):
    mycursor = conexao.cursor()
    sql = f"UPDATE alunos SET{coluna} = %s WHERE id_alunos = %s"
    mycursor.execute(sql, (nome, id))
    conexao.commit()

def listar_alunos(alunos):
    print("\n" + "=" * 105)
    print(" LISTA DE ALUNOS".center(105))
    print("=" *105)
    print(
        f"{'ID':<5}"
        f"{'NOME':<20}"
        f"{'EMAIL':<30}"
        f"{'TELEFONE':<15}"
        f"{'NASCIMENTO':<12}"
        f"{'CIDADE':<15}"
        f"{'STATUS':10}"
    )
    print("=" *105)

    for aluno in alunos:
        print(
            f"{aluno[0]:<5}"
            f"{aluno[1]:<20}"
            f"{aluno[2]:<30}"
            f"{aluno[3]:<15}"
            f"{str(aluno[4]):<12}"
            f"{aluno[5]:<15}"
            f"{aluno[6]:10}"
        )
    print("=" *105)

while True:
    limpar()
    print("SISTEMA ESCOLAR")
    print("\t[1] CADASTRAR ALUNO")
    print("\t[2] LISTAR ALUNOS")
    print("\t[3] ALTERAR ALUNO")
    print("\t[4] EXCLUIR ALUNO")
    print("\t[5] SAIR")

    opcao = int(input("Opção: "))

    match opcao:
        case 1:
            limpar()         
            nome = input("Nome: ")
            email = input("email: ")
            telefone = input("Telefone: ")
            data_nascimento = input("Data nascimento (aaaa-mm-dd): ")
            cidade = input("Cidade: ")
            status_aluno = 'Ativo'

            bd = conexao.cursor()
            sql = "INSERT INTO alunos(nome, email, telefone, data_nascimento, cidade, status_aluno) VALUES(%s, %s, %s, %s, %s, %s)" 
            valores = (nome, email, telefone, data_nascimento, cidade, status_aluno)
            bd.execute(sql, valores)
            
            conexao.commit()

            input("Aluno cadastrado. ENTER para continuar...")
        case 2:
            limpar()
            bd = conexao.cursor()
            sql = "SELECT * FROM alunos"             
            bd.execute(sql)
            alunos = bd.fetchall()
            listar_alunos(alunos)            
            input("Aluno cadastrado. ENTER para continuar...")
   
        case 3:
            limpar()
            nome = input("Digite o nome do Aluno: ")
            bd = conexao.cursor()
            sql = "SELECT * FROM alunos WHERE nome LIKE %s"             
            t = (f"%{nome}%",)
            bd.execute(sql, t)
            alunos = bd.fetchall()
            if len(alunos):
                listar_alunos(alunos)
            else:
                print("Não encontrado")

            id = int(input("Informe o ID do usuário: "))  

            while True:      
                op = str(input("Qual a coluna deseja alterar? "))

                if op == 'NOME':
                    nome = input("Nome: ")
                    atualiza('NOME', nome, id)
                    break

                elif op == 'EMAIL':
                    email = input("Email: ")
                    atualiza('EMAIL', email, id)
                    break

                elif op == 'TELEFONE':
                    telefone = input("Telefone: ") 
                    atualiza('TELEFONE', telefone, id)
                    break

                elif op == 'NASCIMENTO':
                    nascimento = input("Nascimento: ")
                    atualiza('NASCIMENTO', nascimento, id) 
                    break

                elif op == 'CIDADE':
                    cidade = input("Cidade: ")
                    atualiza('CIDADE', cidade, id) 
                    break

                else:
                    print("Opção Inválida")
                    input("ENTER para continuar...")


        case 4:
            limpar()
            nome = input("Digite o nome do Aluno: ")
            bd = conexao.cursor()
            sql = "SELECT * FROM alunos WHERE nome LIKE %s"             
            t = (f"%{nome}%",)
            bd.execute(sql, t)
            alunos = bd.fetchall()
            if len(alunos):
                listar_alunos(alunos)
            else:
                print("Não encontrado")
            
            id = int(input("Informe o ID do Aluno: ")) 
            mycursor = conexao.cursor()
            sql = "DELETE FROM alunos WHERE id_aluno = %s"
            mycursor.execute(sql,(id,))
            conexao.commit()

        case 5:
            pass

        case _:
            pass
