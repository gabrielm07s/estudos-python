n = int(input())

turmas = {}
for i in range(n):
    aluno, turma = input().split()

    if turma not in turmas:
        turmas[turma] = []

    turmas[turma].append(aluno)

print(turmas)
turma_a = [
    nome for turma, l_aluno in turmas.items() if turma == "A" for nome in l_aluno
]
turma_b = [
    nome for turma, l_aluno in turmas.items() if turma == "B" for nome in l_aluno
]
print(f"Turma A: {turma_a}")
print(f"Turma B: {turma_b}")
