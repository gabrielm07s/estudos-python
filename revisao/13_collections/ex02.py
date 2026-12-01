from collections import Counter

palavra = input()
contagem = Counter(palavra)

((letra, frequencia),) = contagem.most_common(1)
print(f"{letra}: {frequencia}")
