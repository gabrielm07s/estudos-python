nome_funcionario = input("Funcionário: ").strip().lower()
valor_hora = float(input("Valor da hora: R$ "))
horas_trabalhadas = int(input("Horas trabalhadas: "))

salario_bruto = valor_hora * horas_trabalhadas
desconto = salario_bruto * 0.11
salario_liquido = salario_bruto - desconto

print(f"\nRecibo de {nome_funcionario.title()}")
print(f"{'Bruto':<9}: R$ {salario_bruto:>11,.2f}")
print(f"{'Desconto':<9}: R$ {desconto:>11,.2f}")
print(f"{'Líquido':<9}: R$ {salario_liquido:>11,.2f}")
