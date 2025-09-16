from collections import deque

# Filas
fila_prioritaria = deque()
fila_normal = deque()
atendidos = []

def eh_prioritario(idade, gestante, pcd):
    return idade >= 60 or gestante or pcd

def adicionar_cliente():
    nome = input("Nome: ")
    idade = int(input("Idade: "))
    gestante = input("Gestante (s/n): ").lower() == "s"
    pcd = input("PCD (s/n): ").lower() == "s"

    cliente = {"nome": nome, "idade": idade, "gestante": gestante, "pcd": pcd}

    if eh_prioritario(idade, gestante, pcd):
        fila_prioritaria.append(cliente)
        print(f"{nome} entrou na fila prioritária.")
    else:
        fila_normal.append(cliente)
        print(f"{nome} entrou na fila normal.")

def atender_proximo():
    if fila_prioritaria:
        cliente = fila_prioritaria.popleft()
        print(f"Atendendo prioritário: {cliente['nome']}")
    elif fila_normal:
        cliente = fila_normal.popleft()
        print(f"Atendendo normal: {cliente['nome']}")
    else:
        print("Nenhum cliente na fila.")
        return
    atendidos.append(cliente)

def listar_filas():
    print("\nFila Prioritária:")
    for c in fila_prioritaria:
        print(f" - {c['nome']} ({c['idade']} anos)")
    print("\nFila Normal:")
    for c in fila_normal:
        print(f" - {c['nome']} ({c['idade']} anos)")

def relatorio():
    total_atendidos = len(atendidos)
    total_prioritarios = sum(1 for c in atendidos if eh_prioritario(c['idade'], c['gestante'], c['pcd']))
    perc_prioritarios = (total_prioritarios / total_atendidos * 100) if total_atendidos > 0 else 0

    print("\n--- RELATÓRIO ---")
    print(f"Total atendidos: {total_atendidos}")
    print(f"Atendidos prioritários: {total_prioritarios} ({perc_prioritarios:.1f}%)")
    print(f"Na fila prioritária: {len(fila_prioritaria)}")
    print(f"Na fila normal: {len(fila_normal)}")

def menu():
    while True:
        print("\n--- MENU ---")
        print("1 - Adicionar cliente")
        print("2 - Atender próximo")
        print("3 - Listar filas")
        print("4 - Relatório")
        print("5 - Sair")
        opcao = input("Escolha: ")

        if opcao == "1":
            adicionar_cliente()
        elif opcao == "2":
            atender_proximo()
        elif opcao == "3":
            listar_filas()
        elif opcao == "4":
            relatorio()
        elif opcao == "5":
            print("Encerrando...")
            break
        else:
            print("Opção inválida.")

# Executa o menu
menu()