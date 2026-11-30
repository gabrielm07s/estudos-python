dicionario = {(0, 0): "Origem", (1, 2): "Escola", (3, 4): "Mercado"}
x, y = map(int, input().split())

print(dicionario.get((x, y), "Não encontrado"))
