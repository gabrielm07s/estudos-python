nome = input()
idade = int(input())
profissao = input()

dicionario = {"nome": nome, "idade": idade, "profissao": profissao}

cidade = input()
dicionario["cidade"] = cidade

nova_idade = int(input())
dicionario["idade"] = nova_idade

print(dicionario)

print("\nExibindo chave e valor:")
for chave, valor in dicionario.items():
    print(f"{chave.title()}: {valor}")

print('\nRemovendo a chave "{{profissão}}"')
removido = dicionario.pop("profissao")
print(f"Elemento removido: {removido} | Dicionário: {dicionario}")

print("\nVerificando se uma chave existe")
chave = input()
print("Existe" if chave in dicionario else "Não existe")
# ou
print(dicionario.get(chave, "Não informado"))

print("\nExibindo todas as chaves do dicionário:")
for chave in dicionario:
    print(chave)

print("\nExibindo todos os valores do dicionário:")
for valor in dicionario.values():
    print(valor)

print("\nExibindo pares de chave e valor:")
for chave, valor in dicionario.items():
    print(f"{chave} -> {valor}")
