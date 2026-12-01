from collections import deque

numeros = deque(map(int, input().split()))
k = int(input())

numeros.rotate(k)
print(list(numeros))
