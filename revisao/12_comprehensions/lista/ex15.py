numeros = map(int, input().split())
multiplos_tres = [x for x in numeros if x % 3 == 0]
print(multiplos_tres)
print(f"Total: {len(multiplos_tres)}")
