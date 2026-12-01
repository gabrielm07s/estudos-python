numeros = map(int, input().split())
soma = sum(num**3 for num in numeros)
print(soma)
