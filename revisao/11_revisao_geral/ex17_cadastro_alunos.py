alunos = {}

for i in range(3):
    nome = input(f"Nome do aluno {i + 1}º: ").lower()
    nota1 = float(input("  Nota 1: "))
    nota2 = float(input("  Nota 2: "))
    nota3 = float(input("  Nota 3: "))
    notas_aluno = [nota1, nota2, nota3]

    alunos[nome] = notas_aluno

for aluno, notas in alunos.items():
    media_aluno = sum(notas) / len(notas)
    situacao = "APROVADO" if media_aluno >= 7 else "REPROVADO"
    print(f"{aluno:<6} | Média: {media_aluno:.2f} | Situação: {situacao}")

aluno, notas = max(alunos.items(), key=lambda x: sum(x[1]) / len(x[1]))
media = sum(notas) / len(notas)
print(f"Melhor aluno: {aluno.title()} ({media:.2f})")
