matriz = []

for i in range(3):
    matriz_linha = []
    for j in range(3):
        matriz_linha.append(int(input(f"Elemento [{i}][{j}]: ")))
    matriz.append(matriz_linha)

print("\nMATRIZ:")
for linha in matriz:
    for valor in linha:
        print(f"{valor:^3}", end=" ")
    print()

soma_linhas = [sum(x) for x in matriz]
soma_colunas = [sum(x) for x in zip(*matriz)]
soma_dp = sum(matriz[i][i] for i in range(len(matriz)))
soma_ds = sum(linha[-i - 1] for i, linha in enumerate(matriz))

print("\nSOMA DAS LINHAS:")
for linha, soma in enumerate(soma_linhas):
    print(f"Soma linha {linha + 1}º: {soma}")

print("\nSOMA DAS COLUNAS:")
for coluna, soma in enumerate(soma_colunas):
    print(f"Soma coluna {coluna + 1}º: {soma}")

print("\nSOMA DAS DIAGONAIS:")
print(f"Soma Diagonal Principal: {soma_dp}")
print(f"Soma Diagonal Secundária: {soma_ds}")

matriz_transposta = list(zip(*matriz))
print("\nMATRIZ TRANSPOSTA:")
for linha in matriz_transposta:
    for valor in linha:
        print(f"{valor:^3}", end=" ")
    print()
