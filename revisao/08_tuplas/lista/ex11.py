nome = input()
idade = int(input())
cidade = input()

dados = (nome, idade, cidade)
print(dados)

nome, idade, cidade = dados
print(f"Nome: {nome} | Idade: {idade} | Cidade: {cidade}")
