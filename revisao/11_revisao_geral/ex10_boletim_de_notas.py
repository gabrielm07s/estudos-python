notas = []
qtd_alunos = int(input("Quantidade de alunos: "))

for i in range(qtd_alunos):
    notas.append(float(input(f"Nota do aluno {i + 1}: ")))

notas_ordenadas = sorted(notas, reverse=True)
media = sum(notas) / len(notas)
maior_nota = max(notas)
menor_nota = min(notas)

print(f"Notas (maior para menor): {notas_ordenadas}")
print(f"Média: {media:.2f} | Acima da média: {len([x for x in notas if x > media])}")
print(f"Maior: {maior_nota:.1f} (aluno {notas.index(maior_nota) + 1})")
print(f"Menor: {menor_nota:.1f} (aluno {notas.index(menor_nota) + 1})")
