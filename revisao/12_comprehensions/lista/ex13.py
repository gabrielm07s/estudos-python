a = input().split()
b = input().split()

pares_ab = ((x, y) for x in a for y in b)
print(list(pares_ab))
