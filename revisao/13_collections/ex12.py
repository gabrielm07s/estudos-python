from collections import namedtuple
from math import sqrt

Ponto = namedtuple("Ponto", ["x", "y"])
x, y = map(int, input().split())
p = Ponto(x, y)

print(f"{p}")
print(f"x={p.x}, y={p.y}")

distancia = sqrt(p.x**2 + p.y**2)
print(f"Distância: {distancia}")
