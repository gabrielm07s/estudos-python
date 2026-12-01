n = int(input())

eventos = []
for i in range(n):
    eventos.append({n.strip().title() for n in input().split(",")})

apenas_um_evento = set.union(*eventos) - set.intersection(*eventos)
print(apenas_um_evento)
