turma_python = {aluno.strip().title() for aluno in input("Python: ").lower().split(",")}
turma_java = {aluno.strip().title() for aluno in input("Java: ").lower().split(",")}

print(f"{'Nos dois':<12}: {sorted(turma_python & turma_java)}")
print(f"{'Só Python':<12}: {sorted(turma_python - turma_java)}")
print(f"{'Só Java':<12}: {sorted(turma_java - turma_python)}")
print(f"{'Total':<12}: {len(turma_python | turma_java)}")
