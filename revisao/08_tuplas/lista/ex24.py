n = int(input())

lista_produtos = []
for i in range(n):
    nome, preco = input().split()
    preco = float(preco)

    lista_produtos.append(
        (nome, preco),
    )

lista_produtos_ordenados = sorted(lista_produtos, key=lambda p: p[1])
print("\nPRODUTOS:")
for nome, preco in lista_produtos_ordenados:
    print(f"{nome:<9} R$ {preco:>9.2f}")
print(f"Total: R$ {sum([preco for _, preco in lista_produtos_ordenados]):.2f}")
