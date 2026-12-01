dicionario = {}

for i in range(5):
    nome, nota = input().split()
    nota = float(nota)

    dicionario[nome] = nota

print(dicionario)

media = sum(dicionario.values()) / len(dicionario)
print(f"\nMédia: {media:.1f}")

aluno_maior_nota = max(dicionario.items(), key=lambda x: x[1])
aluno_menor_nota = min(dicionario.items(), key=lambda x: x[1])
print(f"ALUNO MAIOR NOTA: {aluno_maior_nota[0]}: {aluno_maior_nota[1]}")
print(f"ALUNO MENOR NOTA: {aluno_menor_nota[0]}: {aluno_menor_nota[1]}")

print("\nALUNOS APROVADOS:")
alunos_aprovados = {aluno: nota for aluno, nota in dicionario.items() if nota >= 7}
for aluno, nota in alunos_aprovados.items():
    print(f"{aluno}: {nota:.1f}")
