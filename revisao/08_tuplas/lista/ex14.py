numeros = tuple(map(int, input().split()))
indice = int(input())
novo_valor = int(input())
print(f"Original: {numeros}")

lista_numeros = list(numeros)
lista_numeros[indice] = novo_valor
nova_tupla = tuple(lista_numeros)
print(f"Nova: {nova_tupla}")
