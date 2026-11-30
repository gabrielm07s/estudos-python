texto = input("Texto: ").lower()
frequencia = {}

for p in ".,!?;:\"'()-":
    texto = texto.replace(p, "")

texto = texto.split()

for palavra in texto:
    frequencia[palavra] = frequencia.get(palavra, 0) + 1

frequencia_ordenada = sorted(
    frequencia.items(), key=lambda palavra: palavra[1], reverse=True
)
print("Top 3: ")
for palavra, contagem in frequencia_ordenada[:3]:
    print(f"    {palavra:<9} {contagem}")
