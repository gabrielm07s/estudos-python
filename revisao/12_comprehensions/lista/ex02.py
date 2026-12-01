sequencia = list(map(int, input().split()))
pares = [x for x in sequencia if x % 2 == 0]

print(f"Sequência: {list(sequencia)}")
print(f"Pares: {pares}")
