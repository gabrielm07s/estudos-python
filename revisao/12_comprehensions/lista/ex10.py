matriz = [[linha for linha in map(int, input().split())] for _ in range(2)]
matriz_transposta = list(zip(*matriz))

for i in range(len(matriz_transposta)):
    print(list(matriz_transposta[i]))
