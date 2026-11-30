numeros = [int(x) for x in input("Números: ").split()]
sem_repetidos = []

for n in numeros:
    if n not in sem_repetidos:
        sem_repetidos.append(n)

print(f"Original: {numeros}")
print(f"Sem repetidos: {sem_repetidos}")
print(f"Pares: {[x for x in sem_repetidos if x % 2 == 0]}")
print(f"Ímpares: {[x for x in sem_repetidos if x % 2 != 0]}")
print(f"Invertida: {sem_repetidos[::-1]}")
