produtos = (("Caneta", 2.5), ("Caderno", 18.9), ("Mochila", 129.9), ("Lápis", 1.75))
for produto, preco in produtos:
    print(f"{produto:<10} R$ {preco:>8.2f}")

mais_caro = max(produtos, key=lambda x: x[1])
mais_barato = min(produtos, key=lambda x: x[1])
total = sum(produto[1] for produto in produtos)
print(f"\n{'Mais caro':<12}: {mais_caro[0]} ({mais_caro[1]:.2f})")
print(f"{'Mais barato':<12}: {mais_barato[0]} ({mais_barato[1]:.2f})")
print(f"{'Total':<12}: R$ {total:.2f}")

nome = input("\nProduto: ").strip().title()

produto_encontrado = False
for produto in produtos:
    if nome in produto:
        produto_encontrado = True
        print(f"{nome} custa R$ {produto[1]:.2f}")

if not produto_encontrado:
    print("Produto não encontrado")
