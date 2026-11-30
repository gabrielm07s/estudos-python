import math

x1, y1 = map(int, input().split())
x2, y2 = map(int, input().split())

d = math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)
ponto_medio = (((x2 + x1) / 2.0), ((y2 + y1) / 2.0))

print(f"Distância: {d:.2f}")
print(f"Ponto médio: {ponto_medio}")
