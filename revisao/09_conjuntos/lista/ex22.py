n = int(input())

eventos = []
for i in range(n):
    eventos.append({n.strip().title() for n in input().split(",")})

participaram_todos_eventos = None
for e in eventos:
    if participaram_todos_eventos is None:
        participaram_todos_eventos = e
    else:
        participaram_todos_eventos = participaram_todos_eventos.intersection(e)

if participaram_todos_eventos is not None:
    print(sorted(participaram_todos_eventos))
