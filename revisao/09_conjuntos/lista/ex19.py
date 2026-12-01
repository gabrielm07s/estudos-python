produto1 = {n.strip() for n in input().lower().split(",")}
produto2 = {n.strip() for n in input().lower().split(",")}

print(f"Nas duas: {produto1 & produto2}")
print(f"Só na loja 1: {produto1 - produto2}")
