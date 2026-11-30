numeros = tuple(map(int, input().split()))
valor = int(input())

print(f"{'Existe' if valor in numeros else 'Não existe'}")
