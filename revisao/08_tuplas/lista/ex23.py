n = int(input())

lista_produtos = []
for i in range(n):
    nome, preco = input().split()
    preco = float(preco)

    lista_produtos.append(
        (nome, preco),
    )

print("\nPRODUTOS:")
for nome, preco in lista_produtos:
    print(f"{nome:<9} R$ {preco:>9.2f}")
print(f"Total: R$ {sum([preco for _, preco in lista_produtos]):.2f}")
