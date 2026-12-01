palavra = input()
frequencia = {}

for letra in palavra:
    frequencia[letra] = frequencia.get(letra, 0) + 1

for chave, valor in sorted(frequencia.items()):
    print(f"{chave}: {valor}")
