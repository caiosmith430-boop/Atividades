print("--- SISTEMA DE VENDA ---")
cliente = input("Digite o nome do cliente: ")
produto_5 = input("Digite o nome do produto: ")
quantidade = int(input("Digite a quantidade comprada: "))
preco_unitario = float(input("Digite o preço unitário: "))

total_compra = quantidade * preco_unitario

print("=" * 32)
print("       NOTA DA COMPRA")
print("=" * 32)
print(f"Cliente: {cliente}")
print(f"Produto: {produto_5}")
print(f"Quantidade: {quantidade}")
print(f"Preço unitário: R$ {preco_unitario:.2f}")
print(f"Total da compra: R$ {total_compra:.2f}")
print("=" * 32)
print("Obrigado pela preferência!")