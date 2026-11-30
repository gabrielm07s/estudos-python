numeros = tuple(map(int, input().split()))
vistos = []
repetidos = []

for n in numeros:
    if n not in vistos:
        vistos.append(n)
    elif n not in repetidos:
        repetidos.append(n)

print(f"Repetidos: {repetidos}")
