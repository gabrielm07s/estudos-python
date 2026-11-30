pessoas = ()
for i in range(3):
    nome, idade = input().split()
    idade = int(idade)

    pessoas += ((nome, idade),)

print(pessoas)
