cadastro = {1: {"nome": "Ana", "salario": 4000}, 2: {"nome": "Bia", "salario": 5500}}
id = int(input())

if id in cadastro:
    funcionario = cadastro.get(id)
    if funcionario is not None:
        print(f"{funcionario['nome']}: R$ {funcionario['salario']:.2f}")
else:
    print("ID inexistente")
