n = int(input())

produtos = {}
for i in range(n):
    produto, preco = input().split()
    preco = float(preco)

    produtos[produto] = preco

limite = int(input())

dicionario = {produto: preco for produto, preco in produtos.items() if preco > limite}
print(dicionario)
