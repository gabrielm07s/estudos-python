numeros = tuple(map(int, input().split()))
num = int(input())

try:
    indice = numeros.index(num)
except ValueError:
    raise ValueError("Não encontrado")

print(f"Índice: {indice}")
