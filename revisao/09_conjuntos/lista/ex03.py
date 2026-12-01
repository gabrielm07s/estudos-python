numeros = set(map(int, input().split()))
num = int(input())

numeros.discard(num)
print(numeros)
