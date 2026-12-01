perfil = input()
acao = input()

leitor = {"ler"}
editor = {"ler", "escrever"}
admin = {"ler", "escrever", "apagar"}

if perfil == "leitor":
    if acao in leitor:
        print("Permitido")
    else:
        print("Negado")
        print(f"Falta: {leitor - {acao}}")
elif perfil == "editor":
    if acao in editor:
        print("Permitido")
    else:
        print("Negado")
        print(f"Falta: {editor - {acao}}")
elif perfil == "admin":
    if acao in admin:
        print("Permitido")
    else:
        print("Negado")
        print(f"Falta: {admin - {acao}}")
