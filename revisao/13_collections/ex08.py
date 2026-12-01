from collections import deque

fila_atendimento = deque()
while True:
    opcao, *nome = input().split()

    match opcao:
        case "fim":
            print(f"Na fila: {list(fila_atendimento)}")
            break
        case "entra":
            fila_atendimento.append(" ".join(nome))
        case "atende":
            atendido = fila_atendimento.popleft()
            print(f"Atendido: {atendido}")
