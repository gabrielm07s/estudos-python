from collections import defaultdict

n = int(input())

pessoas = ()
for i in range(n):
    nome, cidade = input().split()
    pessoas += ((nome, cidade),)

por_cidade = defaultdict(list)

for nome, cidade in pessoas:
    por_cidade[cidade].append(nome)

for cidade, nomes in dict(por_cidade).items():
    print(f"{cidade}: {nomes}")
