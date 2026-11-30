qtd_num = 0
soma = 0
menor = None
maior = None

while True:
    num = float(input("Número (0 para sair): "))

    if num == 0:
        break

    qtd_num += 1
    soma += num

    if maior is None or num > maior:
        maior = num

    if menor is None or num < menor:
        menor = num

if qtd_num == 0:
    print("Nenhum valor informado")
else:
    print(f"Quantidade: {qtd_num}")
    print(f"Soma: {soma:.2f}")
    print(f"Média: {soma / qtd_num:.2f}")
    print(f"Maior: {maior:.1f}")
    print(f"Menor: {menor:.1f}")
