print("--- BOLETIM DO ALUNO ---")
aluno = input("Digite o nome do aluno: ")
nota1 = float(input("Digite a Nota 1: "))
nota2 = float(input("Digite a Nota 2: "))
nota3 = float(input("Digite a Nota 3: "))

media = (nota1 + nota2 + nota3) / 3
situacao = "Aprovado" if media >= 7.0 else "Reprovado"

print(f"Aluno: {aluno}")
print(f"Nota 1: {nota1:.2f}")
print(f"Nota 2: {nota2:.2f}")
print(f"Nota 3: {nota3:.2f}")
print(f"Média final: {media:.2f}")
print(f"Situação: {situacao}\n")