a = int(input())
b = int(input())
print(f"Antes: {a=}, {b=}")

a, b = b, a
print(f"Depois: {a=}, {b=}")
