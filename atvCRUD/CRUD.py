import json
import os

ARQUIVO_DADOS = "produtos.json"
produtos = []


def carregar_dados(exibir_mensagem=True):
    """Carrega os produtos de produtos.json para a lista em memória."""
    global produtos
    if not os.path.exists(ARQUIVO_DADOS):
        if exibir_mensagem:
            print(f"Arquivo '{ARQUIVO_DADOS}' ainda não existe. Iniciando com lista vazia.")
        return

    try:
        with open(ARQUIVO_DADOS, "r", encoding="utf-8") as arquivo:
            dados = json.load(arquivo)
            if isinstance(dados, list):
                produtos = dados
                if exibir_mensagem:
                    print(f"Dados carregados de '{ARQUIVO_DADOS}' ({len(produtos)} produto(s)).")
            else:
                if exibir_mensagem:
                    print("Formato inválido no arquivo JSON. Lista mantida.")
    except (json.JSONDecodeError, OSError) as erro:
        print(f"Erro ao carregar '{ARQUIVO_DADOS}': {erro}")


def salvar_dados():
    """Salva a lista de produtos em produtos.json."""
    try:
        with open(ARQUIVO_DADOS, "w", encoding="utf-8") as arquivo:
            json.dump(produtos, arquivo, indent=4, ensure_ascii=False)
        print(f"Dados salvos com sucesso em '{ARQUIVO_DADOS}'.")
    except OSError as erro:
        print(f"Erro ao salvar dados em '{ARQUIVO_DADOS}': {erro}")


def buscar_por_codigo(codigo):
    """Retorna o dicionário do produto com o código informado ou None."""
    for produto in produtos:
        if produto["codigo"] == codigo:
            return produto
    return None


def exibir_produto(produto):
    """Exibe os dados formatados de um único produto."""
    print(
        f"Código: {produto['codigo']} | "
        f"Nome: {produto['nome']} | "
        f"Categoria: {produto['categoria']} | "
        f"Preço: R$ {produto['preco']:.2f} | "
        f"Quantidade: {produto['quantidade']}"
    )


def ler_inteiro(mensagem):
    """Lê um número inteiro com validação simples."""
    while True:
        try:
            return int(input(mensagem))
        except ValueError:
            print("Entrada inválida. Digite um número inteiro.")


def ler_float(mensagem):
    """Lê um número decimal com validação simples."""
    while True:
        try:
            return float(input(mensagem).replace(",", "."))
        except ValueError:
            print("Entrada inválida. Digite um número válido (ex.: 150.00).")


def cadastrar_produto():
    """Opção 1 — CREATE"""
    print("\n--- Cadastrar Produto ---")
    codigo = ler_inteiro("Código do produto (inteiro): ")
    if buscar_por_codigo(codigo) is not None:
        print(f"Já existe um produto cadastrado com o código {codigo}.")
        return

    nome = input("Nome do produto: ").strip()
    categoria = input("Categoria (Ex.: Hardware, Periférico, Acessório): ").strip()
    preco = ler_float("Preço (R$): ")
    quantidade = ler_inteiro("Quantidade em estoque: ")

    novo_produto = {
        "codigo": codigo,
        "nome": nome,
        "categoria": categoria,
        "preco": preco,
        "quantidade": quantidade,
    }
    produtos.append(novo_produto)
    print(f"Produto '{nome}' cadastrado com sucesso!")


def listar_produtos():
    """Opção 2 — READ (Todos)"""
    print("\n--- Lista de Produtos ---")
    if not produtos:
        print("Nenhum produto cadastrado.")
        return

    for produto in produtos:
        exibir_produto(produto)


def buscar_produto():
    """Opção 3 — READ (Por código)"""
    print("\n--- Buscar Produto ---")
    if not produtos:
        print("Nenhum produto cadastrado.")
        return

    codigo = ler_inteiro("Digite o código do produto: ")
    produto = buscar_por_codigo(codigo)
    if produto is None:
        print(f"Produto com código {codigo} não encontrado.")
    else:
        exibir_produto(produto)


def atualizar_produto():
    """Opção 4 — UPDATE"""
    print("\n--- Atualizar Produto ---")
    if not produtos:
        print("Nenhum produto cadastrado.")
        return

    codigo = ler_inteiro("Digite o código do produto que deseja alterar: ")
    produto = buscar_por_codigo(codigo)
    if produto is None:
        print(f"Produto com código {codigo} não encontrado.")
        return

    print("Produto atual:")
    exibir_produto(produto)
    print("Informe os novos dados (pressione Enter para manter o valor atual):")

    novo_nome = input(f"Novo nome [{produto['nome']}]: ").strip()
    nova_categoria = input(f"Nova categoria [{produto['categoria']}]: ").strip()

    novo_preco_str = input(f"Novo preço [{produto['preco']:.2f}]: ").strip()
    nova_qtd_str = input(f"Nova quantidade [{produto['quantidade']}]: ").strip()

    if novo_nome:
        produto["nome"] = novo_nome
    if nova_categoria:
        produto["categoria"] = nova_categoria
    if novo_preco_str:
        try:
            produto["preco"] = float(novo_preco_str.replace(",", "."))
        except ValueError:
            print("Preço inválido; valor anterior mantido.")
    if nova_qtd_str:
        try:
            produto["quantidade"] = int(nova_qtd_str)
        except ValueError:
            print("Quantidade inválida; valor anterior mantido.")

    print("Produto atualizado com sucesso!")


def excluir_produto():
    """Opção 5 — DELETE"""
    print("\n--- Excluir Produto ---")
    if not produtos:
        print("Nenhum produto cadastrado.")
        return

    codigo = ler_inteiro("Digite o código do produto que deseja excluir: ")
    produto = buscar_por_codigo(codigo)
    if produto is None:
        print(f"Produto com código {codigo} não encontrado.")
        return

    produtos.remove(produto)
    print(f"Produto '{produto['nome']}' (código {codigo}) removido com sucesso.")


def exibir_menu():
    """Exibe o menu principal."""
    print("\n" + "=" * 38)
    print("   SISTEMA DE PRODUTOS - INFORMÁTICA")
    print("=" * 38)
    print("1. Cadastrar produto")
    print("2. Listar produtos")
    print("3. Buscar produto")
    print("4. Atualizar produto")
    print("5. Excluir produto")
    print("6. Salvar dados em arquivo")
    print("7. Carregar dados do arquivo")
    print("8. Sair")
    print("=" * 38)


def main():
    carregar_dados(exibir_mensagem=True)

    while True:
        exibir_menu()
        opcao = input("Escolha uma opção (1-8): ").strip()

        if opcao == "1":
            cadastrar_produto()
        elif opcao == "2":
            listar_produtos()
        elif opcao == "3":
            buscar_produto()
        elif opcao == "4":
            atualizar_produto()
        elif opcao == "5":
            excluir_produto()
        elif opcao == "6":
            salvar_dados()
        elif opcao == "7":
            carregar_dados(exibir_mensagem=True)
        elif opcao == "8":
            resposta = input("Deseja salvar os dados no arquivo antes de sair? (s/n): ").strip().lower()
            if resposta in ("s", "sim"):
                salvar_dados()
            print("Encerrando o programa. Até logo!")
            break
        else:
            print("Opção inválida. Escolha um número de 1 a 8.")


if __name__ == "__main__":
    main()