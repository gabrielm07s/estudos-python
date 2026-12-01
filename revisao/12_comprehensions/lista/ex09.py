n = int(input())

matriz = [[1 if i == j else 0 for i in range(n)] for j in range(n)]

for i in range(n):
    print(matriz[i])
