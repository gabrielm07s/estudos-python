frase = input().split()
palavras_3mais = [x.upper() for x in frase if len(x) > 3]

print(f"Frase: {frase}")
print(f"{palavras_3mais}")
