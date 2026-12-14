class ContaBancaria:
    def __init__(self, titular: str, saldo: float = 0.0):
        self.titular = titular
        self.saldo = saldo if saldo >= 0 else 0.0

    def depositar(self, valor: float) -> None:
        if valor > 0:
            self.saldo += valor
            print(f"Depósito de R$ {valor:.2f} realizado com sucesso.")
            self.exibir_saldo()
        else:
            print("Erro: o valor do depósito deve ser maior que zero.")

    def exibir_saldo(self) -> None:
        print(f"Saldo atual de {self.titular}: R$ {self.saldo:.2f}")

    def sacar(self, valor: float) -> None:
        if valor <= 0:
            print("Erro: o valor do saque deve ser maior que zero.")
        elif valor <= self.saldo:
            self.saldo -= valor
            print(f"Saque de R$ {valor:.2f} realizado com sucesso.")
            self.exibir_saldo()
        else:
            print(
                f"Erro: saldo insuficiente para sacar R$ {valor:.2f}. "
                f"Saldo disponível: R$ {self.saldo:.2f}."
            )


def ler_valor(mensagem: str) -> float | None:
    entrada = input(mensagem).strip().replace(",", ".")
    try:
        return float(entrada)
    except ValueError:
        print("Erro: digite um número válido.")
        return None


def menu_interativo() -> None:
    titular = input("Digite o nome do titular da conta: ").strip() or "Cliente"

    saldo_inicial = None
    while saldo_inicial is None:
        valor_inicial = ler_valor("Digite o saldo inicial (ou 0): ")
        if valor_inicial is not None:
            if valor_inicial < 0:
                print("Aviso: saldo inicial negativo não permitido. Definindo como R$ 0.00.")
                saldo_inicial = 0.0
            else:
                saldo_inicial = valor_inicial

    conta = ContaBancaria(titular, saldo_inicial)
    print(f"\nConta criada para {conta.titular}.")
    conta.exibir_saldo()

    while True:
        print("\n--- Escolha uma operação ---")
        print("1 - Depositar")
        print("2 - Consultar saldo")
        print("3 - Sacar")
        print("4 - Sair")

        opcao = input("Opção: ").strip()

        if opcao == "1":
            valor = ler_valor("Valor do depósito: R$ ")
            if valor is not None:
                conta.depositar(valor)
        elif opcao == "2":
            conta.exibir_saldo()
        elif opcao == "3":
            valor = ler_valor("Valor do saque: R$ ")
            if valor is not None:
                conta.sacar(valor)
        elif opcao == "4":
            print("Encerrando o sistema. Até logo!")
            break
        else:
            print("Erro: opção inválida. Escolha entre 1 e 4.")


if __name__ == "__main__":
    menu_interativo()