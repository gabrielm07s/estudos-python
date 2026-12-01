from collections import namedtuple

Pessoa = namedtuple("Pessoa", ["nome", "idade"])

n = int(input())
pessoas = []
for i in range(n):
    nome, idade = input().split()
    idade = int(idade)

    pessoas.append(Pessoa(nome, idade))

for pessoa in sorted(pessoas, key=lambda item: item[1], reverse=True):
    print(f"{pessoa.nome}, {pessoa.idade}")
