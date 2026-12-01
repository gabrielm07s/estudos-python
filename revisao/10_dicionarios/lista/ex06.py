base = {"a": 1, "b": 2}
print(base)

linha = input().strip()

for item in linha.split():
    if "=" in item:
        chave, valor = item.split("=", 1)
        base[chave] = int(valor)

print(base)
