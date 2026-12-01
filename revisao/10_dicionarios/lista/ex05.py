dicionario = {}
for i in range(5):
    nome, nota = input().split()
    nota = float(nota)

    dicionario[nome] = nota

dicionario_ordenado = dict(sorted(dicionario.items(), key=lambda x: x[1], reverse=True))
print(dicionario_ordenado)
