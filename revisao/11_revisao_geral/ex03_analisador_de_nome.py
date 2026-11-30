nome_completo = input("Nome completo: ").strip().lower().title()
nome_completo_formatado = nome_completo.split()
iniciais = [nome[0].upper() for nome in nome_completo_formatado]

print(f"Maiúsculas: {nome_completo.upper()}")
print(f"Letras: {len(nome_completo.replace(' ', ''))}")
print(f"Primeiro: {nome_completo_formatado[0]}")
print(f"Último: {nome_completo_formatado[-1]}")
print(f"Iniciais: {'.'.join(iniciais)}")
print(f"Invertido: {nome_completo[::-1]}")
