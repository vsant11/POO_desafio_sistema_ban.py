from colorama import Fore, Style, init
import textwrap

init(autoreset=True)


class Cliente:
    def __init__(self, nome, cpf, data_nascimento, endereco):
        self.nome = nome
        self.cpf = cpf
        self.data_nascimento = data_nascimento
        self.endereco = endereco

    def __str__(self):
        return f"{self.nome} ({self.cpf})"


class Conta:
    def __init__(self, agencia, numero_conta, cliente):
        self.agencia = agencia
        self.numero_conta = numero_conta
        self.cliente = cliente
        self.saldo = 0
        self.extrato = ""
        self.numero_saques = 0
        self.limite = 1000
        self.limite_saques = 5

    def depositar(self, valor):
        if valor > 0:
            self.saldo += valor
            self.extrato += f"Depósito: R$ {valor:.2f}\n"
            print(Fore.GREEN + "Depósito realizado com sucesso!")
        else:
            print(Fore.RED + "Operação falhou! O valor informado é inválido.")

    def sacar(self, valor):
        excedeu_saldo = valor > self.saldo
        excedeu_limite = valor > self.limite
        excedeu_saques = self.numero_saques >= self.limite_saques

        if excedeu_saldo:
            print(Fore.RED + "Operação falhou! Você não tem saldo suficiente.")
        elif excedeu_limite:
            print(Fore.RED + "Operação falhou! O valor do saque excede o limite.")
        elif excedeu_saques:
            print(Fore.RED + "Operação falhou! Número máximo de saques excedido.")
        elif valor > 0:
            self.saldo -= valor
            self.extrato += f"Saque: R$ {valor:.2f}\n"
            self.numero_saques += 1
            print(Fore.GREEN + "Saque realizado com sucesso!")
        else:
            print(Fore.RED + "Operação falhou! O valor informado é inválido.")

    def exibir_extrato(self):
        print(Fore.YELLOW + "\n ========== EXTRATO ==========")
        print("Não foram realizadas movimentações." if not self.extrato else self.extrato)
        print(f"\n Saldo: R$ {self.saldo:.2f}")
        print(Fore.YELLOW + "\n ========== ####### ==========")

        # Salvar em arquivo
        with open("extrato.txt", "w", encoding="utf-8") as arquivo:
            arquivo.write("EXTRATO BANCÁRIO\n")
            arquivo.write(self.extrato if self.extrato else "Sem movimentações.\n")
            arquivo.write(f"\nSaldo final: R$ {self.saldo:.2f}\n")
            print(Fore.GREEN + "Extrato salvo em 'extrato.txt'.")


class SistemaBancario:
    def __init__(self):
        self.clientes = []
        self.contas = []
        self.AGENCIA = "0001"

    def criar_cliente(self):
        cpf = input(Fore.BLUE + "Informe o seu CPF (Somente Números): ")
        if self.buscar_cliente(cpf):
            print(Fore.RED + "Usuário já existente com esse CPF!")
            return

        nome = input(Fore.BLUE + "Informe o nome completo: ")
        data_nascimento = input(Fore.BLUE + "Informe sua data de nascimento (dd-mm-aaaa): ")
        endereco = input(Fore.BLUE + "Informe o seu endereço (Logradouro, Nro - Bairro - Cidade/Sigla estado): ")

        cliente = Cliente(nome, cpf, data_nascimento, endereco)
        self.clientes.append(cliente)
        print(Fore.GREEN + "Usuário criado com sucesso!")

    def buscar_cliente(self, cpf):
        for cliente in self.clientes:
            if cliente.cpf == cpf:
                return cliente
        return None

    def criar_conta(self):
        cpf = input(Fore.BLUE + "Informe o CPF do usuário: ")
        cliente = self.buscar_cliente(cpf)

        if cliente:
            numero_conta = len(self.contas) + 1
            conta = Conta(self.AGENCIA, numero_conta, cliente)
            self.contas.append(conta)
            print(Fore.GREEN + "Conta criada com sucesso!")
        else:
            print(Fore.RED + "Usuário não encontrado. Criação de conta encerrada!")

    def listar_contas(self):
        for conta in self.contas:
            print("=" * 50)
            print(f"Agência: {conta.agencia}")
            print(f"C/C: {conta.numero_conta}")
            print(f"Titular: {conta.cliente.nome}")
            print("=" * 50)


def menu():
    menu = """\n ======= Menu ======= 
    [1]\tDepositar
    [2]\tSacar
    [3]\tExtrato
    [4]\tCriar Usuário
    [5]\tNova Conta
    [6]\tListar Contas
    [7]\tSair
    => """
    return input(textwrap.dedent(menu))


def main():
    sistema = SistemaBancario()

    while True:
        opcao = menu()

        if opcao == "1":
            numero_conta = int(input("Informe o número da conta: "))
            conta = next((c for c in sistema.contas if c.numero_conta == numero_conta), None)
            if conta:
                valor = float(input("Informe o valor do depósito: "))
                conta.depositar(valor)
            else:
                print(Fore.RED + "Conta não encontrada!")

        elif opcao == "2":
            numero_conta = int(input("Informe o número da conta: "))
            conta = next((c for c in sistema.contas if c.numero_conta == numero_conta), None)
            if conta:
                valor = float(input("Informe o valor do saque: "))
                conta.sacar(valor)
            else:
                print(Fore.RED + "Conta não encontrada!")

        elif opcao == "3":
            numero_conta = int(input("Informe o número da conta: "))
            conta = next((c for c in sistema.contas if c.numero_conta == numero_conta), None)
            if conta:
                conta.exibir_extrato()
            else:
                print(Fore.RED + "Conta não encontrada!")

        elif opcao == "4":
            sistema.criar_cliente()

        elif opcao == "5":
            sistema.criar_conta()

        elif opcao == "6":
            sistema.listar_contas()

        elif opcao == "7":
            print(Fore.BLUE + "Saindo do sistema. Obrigado!")
            break

        else:
            print(Fore.RED + "Operação inválida, selecione novamente.")


main()
