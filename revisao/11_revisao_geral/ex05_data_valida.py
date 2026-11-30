dia = int(input("Dia: "))
mes = int(input("Mês: "))
ano = int(input("Ano: "))
ano_bissexto = ano % 4 == 0 and (ano % 100 != 0 or ano % 400 == 0)

meses_invalidos = (
    (mes in [4, 6, 9, 11] and dia > 30)
    or (not ano_bissexto and mes == 2 and dia > 28)
    or (ano_bissexto and mes == 2 and dia > 29)
)

data_invalida = (
    (dia not in range(1, 32)) or (mes not in range(1, 13)) or meses_invalidos
)


print(f"{dia}/{mes:02d}/{ano}: {'Data inválida' if data_invalida else 'Data válida'}")
