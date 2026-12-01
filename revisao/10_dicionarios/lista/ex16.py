n = int(input())

dicionario = {}
for i in range(n):
    aluno, nota = input().split()
    nota = float(nota)

    dicionario.setdefault(aluno, []).append(nota)

print("\nALUNOS E NOTAS:")
for aluno, notas in dicionario.items():
    print(f"{aluno}: {notas} média {sum(notas) / len(notas)}")
