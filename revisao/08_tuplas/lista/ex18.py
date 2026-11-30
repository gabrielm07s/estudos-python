numeros = tuple(map(int, input().split()))

numeros_crescente = tuple(sorted(numeros))
numeros_decrescente = numeros_crescente[::-1]

print(f"Crescente: {numeros_crescente}")
print(f"Decrescente: {numeros_decrescente}")
