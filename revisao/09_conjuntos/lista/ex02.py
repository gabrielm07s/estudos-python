numeros = set(map(int, input().split()))
n1, n2 = map(int, input().split())
print(f"Antes: {sorted(numeros)}")

numeros.add(n1)
numeros.add(n2)
print(f"Depois: {sorted(numeros)}")
