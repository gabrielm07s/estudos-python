n = int(input())

produtos = {}
for i in range(n):
    produto, preco = input().split()
    preco = float(preco)

    produtos[produto] = preco

produtos_ordenados = dict(sorted(produtos.items(), key=lambda x: x[1], reverse=True))

print("\nPRODUTOS:")
for produto, preco in produtos_ordenados.items():
    print(f"{produto:<9} R$ {preco:>9.2f}")

print(f"Total: R$ {sum(produtos.values()):.2f}")
