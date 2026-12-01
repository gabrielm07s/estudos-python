n = int(input())

categorias = {}
for i in range(n):
    produto, categoria = input().split()

    if categoria not in categorias:
        categorias[categoria] = []

    categorias[categoria].append(produto)

print(categorias)

eletronicos = [
    item
    for categoria, produtos in categorias.items()
    if categoria == "eletronicos"
    for item in [categoria, produtos]
]
perifericos = [
    item
    for categoria, produtos in categorias.items()
    if categoria == "perifericos"
    for item in [categoria, produtos]
]

print(f"{eletronicos[0]}: {eletronicos[1]}")
print(f"{perifericos[0]}: {perifericos[1]}")
