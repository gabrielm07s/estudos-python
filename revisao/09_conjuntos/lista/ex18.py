nomes_evento1 = {n.strip().title() for n in input().lower().split(",")}
nomes_evento2 = {n.strip().title() for n in input().lower().split(",")}

print(f"Nos dois: {sorted(nomes_evento1 & nomes_evento2)}")
print(f"Em pelo menos um: {sorted(nomes_evento1 | nomes_evento2)}")
