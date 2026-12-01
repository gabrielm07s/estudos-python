n = int(input())

alunos = {}
for i in range(n):
    aluno, disciplina, nota = input().split()
    nota = float(nota)

    alunos.setdefault(aluno, {})[disciplina] = nota

print(alunos)
