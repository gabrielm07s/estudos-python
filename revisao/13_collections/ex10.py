from collections import deque

ultimas_chamadas = deque(maxlen=3)
while True:
    chamada = input()

    if chamada == "fim":
        break

    ultimas_chamadas.append(chamada)

print(list(ultimas_chamadas))
