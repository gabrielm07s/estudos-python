frase = sorted(input().lower().split())
frequencia = {}

for palavra in frase:
    frequencia[palavra] = frequencia.get(palavra, 0) + 1

for chave, valor in frequencia.items():
    print(f"{chave}: {valor}")
