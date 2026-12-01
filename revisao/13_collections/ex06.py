from collections import defaultdict

n = int(input())

vendas = defaultdict(int)
for i in range(n):
    vendedor, valor = input().split()
    valor = int(valor)

    vendas[vendedor] += valor

for vendedor, valor in dict(vendas).items():
    print(f"{vendedor}: {valor}")
