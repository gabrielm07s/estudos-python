frase = input("Frase: ").lower()

for p in ".,!?;:\"'()-":
    frase = frase.replace(p, "")

frase = frase.split()
vistas = []
palavra_repetidas = []

for palavra in frase:
    if palavra not in vistas:
        vistas.append(palavra)
    elif palavra not in palavra_repetidas:
        palavra_repetidas.append(palavra)

frase_ordenada = sorted(set(frase))

print(f"{'Total de palavras':<18}: {len(frase)}")
print(f"{'Palavras distintas':<18}: {len(set(frase))}")
print(f"{'Em ordem':<18}: {frase_ordenada}")
print(f"{'Repetidas':<18}: {palavra_repetidas}")
