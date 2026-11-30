import os
import time
from collections import deque


def limpar_tela(segundos=2):
    time.sleep(segundos)
    os.system("cls")
    print()


def cabecalho():
    print("=" * 38)
    print(f"| {'FILA DE ATENDIMENTO':^34} |")
    print("=" * 38)
    print(f"| {'[1] NOVA SENHA':<34} |")
    print(f"| {'[2] CHAMAR':<34} |")
    print(f"| {'[3] FILA':<34} |")
    print(f"| {'[4] ÚLTIMAS CHAMADAS':<34} |")
    print(f"| {'[0] SAIR':<34} |")
    print("=" * 38)


senhas = deque()
ultimas_chamadas = deque(maxlen=3)
senha_atual = 0

while True:
    cabecalho()
    opcao = int(input("Opção: "))

    match opcao:
        case 1:
            senha_atual += 1
            senhas.append(senha_atual)
            print(f"Senha {senha_atual} gerada.")
        case 2:
            if senhas:
                senha_chamada = senhas.popleft()
                ultimas_chamadas.append(senha_chamada)
                print(f"Chamando a senha {senha_chamada}")
            else:
                print("Nenhuma senha na fila")
        case 3:
            print(f"Na fila: {list(senhas)}")
        case 4:
            print(f"Últimas chamadas: {list(ultimas_chamadas)}")
        case 0:
            break
        case _:
            print("Digite um valor válido")

    limpar_tela()
