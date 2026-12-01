numeros1 = set(map(int, input().split()))
numeros2 = set(map(int, input().split()))

print(f"Comum: {sorted(numeros1 & numeros2)}")
print(f"Só na lista 1: {sorted(numeros1 - numeros2)}")
print(f"Só na lista 2: {sorted(numeros2 - numeros1)}")
