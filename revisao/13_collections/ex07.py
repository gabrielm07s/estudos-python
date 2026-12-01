from collections import defaultdict

n = int(input())

cursos = defaultdict(set)
for i in range(n):
    aluno, curso = input().split()

    cursos[aluno].add(curso)

cursos_ordenados = dict(sorted(cursos.items(), key=lambda item: (item[0], item[1])))

for aluno, cursos in cursos_ordenados.items():
    print(f"{aluno}: {list(cursos)}")
