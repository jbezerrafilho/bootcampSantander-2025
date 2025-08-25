saldo = 0
limite = 500
extrato = ""
numero_saques = 0
LIMITE_SAQUES = 3

menu = """
[d] Depositar
[s] Sacar
[e] Extrato
[q] Sair

=> """

while True:
    opcao = input(menu).lower()

    if opcao == "d":
        valor = float(input("Informe o valor para depósito: "))
        if valor > 0:
            saldo += valor
            extrato += f"Depósito: R$ {valor:.2f}\n"
        else:
            print("Valor inválido para depósito.")

    elif opcao == "s":
        if numero_saques >= LIMITE_SAQUES:
            print("Limite de saques atingido.")
            continue

        valor = float(input("Informe o valor para saque: "))
        if valor <= 0:
            print("Valor inválido para saque.")
        elif valor > saldo:
            print("Saldo insuficiente.")
        elif valor > limite:
            print("Valor excede o limite de saque.")
        else:
            saldo -= valor
            extrato += f"Saque: R$ {valor:.2f}\n"
            numero_saques += 1

    elif opcao == "e":
        print("\n================ EXTRATO ================")
        print(extrato if extrato else "Não foram realizadas movimentações.")
        print(f"Saldo: R$ {saldo:.2f}")
        print("Tenha um excelente dia!")
        print("==========================================")

    elif opcao == "q":
        break

    else:
        print("Opção inválida.")
