dicionario = {"a": 1, "b": 2, "c": 3}
dicionario_invertido = {valor: chave for chave, valor in dicionario.items()}

print(f"Dicionário: {dicionario}")
print(f"Dicionário invertido: {dicionario_invertido}")
