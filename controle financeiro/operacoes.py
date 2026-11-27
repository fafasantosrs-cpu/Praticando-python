def registrar_movimento(lista, tipo, descricao, valor):
    movimento = {
        "tipo": tipo,
        "descricao": descricao,
        "valor": valor
    }
    lista.append(movimento)
    print(f"\n✔ {tipo} de R$ {valor:.2f} ({descricao}) registrada com sucesso!")


def calcular_resumo(lista):
    total_entradas = 0.0
    total_saidas = 0.0

    for item in lista:
        if item["tipo"] == "Entrada":
            total_entradas += item["valor"]
        else:
            total_saidas += item["valor"]

    saldo = total_entradas - total_saidas
    return total_entradas, total_saidas, saldo


def mostrar_extrato(lista):
    print("\n--- EXTRATO DE MOVIMENTAÇÕES ---")
    if len(lista) == 0:
        print("Nenhuma movimentação registrada ainda.")
        return

    for i, item in enumerate(lista, start=1):
        sinal = "+" if item["tipo"] == "Entrada" else "-"
        print(f"{i}. [{item['tipo']}] {item['descricao']} -> {sinal} R$ {item['valor']:.2f}")