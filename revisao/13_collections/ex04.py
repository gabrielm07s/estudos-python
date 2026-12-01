from collections import Counter

frase1 = input().split()
frase2 = input().split()

contagem = Counter(frase1) + Counter(frase2)
for letra, frequencia in contagem.items():
    print(f"{letra}: {frequencia}")
