sequencia = list(map(int, input().split()))
pares_impares = [("par" if x % 2 == 0 else "ímpar") for x in sequencia]

print(f"Sequência: {sequencia}")
print(f"{pares_impares}")
