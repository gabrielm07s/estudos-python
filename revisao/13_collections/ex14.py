from collections import namedtuple

Produto = namedtuple("Produto", ["nome", "preco"])

nome = input()
preco = float(input())
p1 = Produto(nome, preco)

p2 = p1._replace(preco=preco * 1.1)
print(p1._asdict())
print(p2._asdict())
