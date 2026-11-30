from collections import Counter

frase = input("Frase: ").lower()

for p in ".,!?;:\"'()- ":
    frase = frase.replace(p, "")

contagem = Counter(frase)
((letra_mais_comum, qtd_mais_comum),) = contagem.most_common(1)
print(f'Mais comum: "{letra_mais_comum}" ({qtd_mais_comum}x)')

print(f"Top 3: {contagem.most_common(3)}")

palavra1 = input("Palavra 1: ").lower().strip()
palavra2 = input("Palavra 2: ").lower().strip()

if Counter(palavra1) == Counter(palavra2):
    print("São anagramas")
else:
    print("Não são anagramas")
