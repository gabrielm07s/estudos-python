from collections import Counter

frase = input().split()
contagem = Counter(frase)

for palavra, frequencia in contagem.most_common(3):
    print(f"{palavra}: {frequencia}")
