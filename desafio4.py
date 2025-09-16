from collections import deque

# Filas
fila_prioritaria = deque()
fila_normal = deque()
atendidos = []

def eh_prioritario(idade, gestante, pcd):
    return idade >= 60 or gestante or pcd

def criar_cliente(nome, idade, gestante,pcd):
    return {"nome": nome, "idade": idade, "gestante": gestante, "pcd": pcd}

def adicionar_cliente():
    nome = input("Nome: ")
    try:
        idade = int(input("Idade: "))
    except ValueError:
        print("Idade inválida, tente novamente.")
        return
    gestante = input("Gestante (s/n): ").lower() == "s"
    pcd = input("PCD (s/n): ").lower() == "s"

    cliente = criar_cliente(nome, idade, gestante,pcd)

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
        tags = []
        if c["idade"] >= 60: tags.append("Idoso")
        if c["gestante"]: tags.append("Gestante")
        if c["pcd"]: tags.append("PCD")
        info = ", ".join(tags) if tags else "Normal"
        print(f" - {c['nome']} ({c['idade']} anos)")

    print("\nFila Normal:")
    for c in fila_normal:
        print(f" -  {c['nome']} ({c['idade']} anos) ")

def listar_atenditos():
    if not atendidos:
        print("\nNenhum cliente atentido ainda .")
    else:
        print("\nAtentidos")
        for c in atendidos:
            print(f" -  {c['nome']} ({c['idade']} anos)")

def relatorio():
    total_atendidos = len(atendidos)
    total_prioritarios = sum(1 for c in atendidos if eh_prioritario(c['idade'], c['gestante'], c['pcd']))
    total_normais = total_atendidos - total_prioritarios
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
        print("4 - Listar atentidos")
        print("5 - Relatório")
        print("6 - Sair")
        opcao = input("Escolha: ")

        if opcao == "1":
            adicionar_cliente()
        elif opcao == "2":
            atender_proximo()
        elif opcao == "3":
            listar_filas()
        elif opcao == "4":
            listar_atenditos()
        elif opcao == "5":
            relatorio()
        elif opcao == "6":
            print("Encerrando...")
            break
        else:
            print("Opção inválida.")

# Executa o menu
menu()