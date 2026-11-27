import operacoes

movimentacoes = []

while True:
    print("\n===============================")
    print("   CONTROLE FINANCEIRO PYTHON  ")
    print("===============================")
    print("1 - Registrar Entrada (Ganho)")
    print("2 - Registrar Saída (Gasto)")
    print("3 - Ver Extrato")
    print("4 - Ver Saldo Total")
    print("0 - Sair")

    opcao = input("Escolha uma opção: ").strip()

    if opcao == "1":
        desc = input("Descrição da entrada (ex: Freela, Corridas): ")
        try:
            valor = float(input("Valor (R$): ").replace(",", "."))
            operacoes.registrar_movimento(movimentacoes, "Entrada", desc, valor)
        except ValueError:
            print("Erro: digite apenas números para o valor.")
        input("\nPressione ENTER para continuar...")

    elif opcao == "2":
        desc = input("Descrição do gasto (ex: Combustível, Almoço): ")
        try:
            valor = float(input("Valor (R$): ").replace(",", "."))
            operacoes.registrar_movimento(movimentacoes, "Saída", desc, valor)
        except ValueError:
            print("Erro: digite apenas números para o valor.")
        input("\nPressione ENTER para continuar...")

    elif opcao == "3":
        operacoes.mostrar_extrato(movimentacoes)
        input("\nPressione ENTER para voltar ao menu...")

    elif opcao == "4":
        entradas, saidas, saldo = operacoes.calcular_resumo(movimentacoes)
        print("\n--- RESUMO FINANCEIRO ---")
        print(f"Total de Entradas: R$ {entradas:.2f}")
        print(f"Total de Saídas:   R$ {saidas:.2f}")
        print(f"Saldo Atual:       R$ {saldo:.2f}")
        input("\nPressione ENTER para voltar ao menu...")

    elif opcao == "0":
        print("Encerrando o sistema. Até logo!")
        break

    else:
        print("Opção inválida! Tente novamente.")