numeros = tuple(map(int, input().split()))
numero_procurar = int(input())

print(f"{numero_procurar} aparece {numeros.count(numero_procurar)} vez(es)")
