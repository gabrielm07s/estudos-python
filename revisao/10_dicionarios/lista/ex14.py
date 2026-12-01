n = int(input())

dicionario = {}
for i in range(n):
    vendedor, valor = input().split()
    valor = float(valor)

    dicionario[vendedor] = dicionario.get(vendedor, 0) + valor

dicionario_ordenado = dict(sorted(dicionario.items(), key=lambda x: x[1], reverse=True))
for i, (vendedor, valor) in enumerate(dicionario_ordenado.items()):
    print(f"{i + 1}º {vendedor}: R$ {valor:.2f}")
