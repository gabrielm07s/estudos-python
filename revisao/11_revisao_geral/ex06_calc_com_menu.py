print("=" * 38)
print(f"| {'CALCULADORA COM MENU':^34} |")
print("=" * 38)
n1 = int(input("Digite um número: "))
n2 = int(input("Digite outro número: "))
op = input("Digite a operação: ")

res = None
match op:
    case "+":
        res = n1 + n2
    case "-":
        res = n1 - n2
    case "*":
        res = n1 * n2
    case "**":
        res = n1**n2
    case "/":
        if n2 == 0:
            print("Divisão por zero não é permitido")
        else:
            res = n1 / n2
    case "//":
        if n2 == 0:
            print("Divisão por zero não é permitido")
        else:
            res = n1 // n2
    case "%":
        if n2 == 0:
            print("Divisão por zero não é permitido")
        else:
            res = n1 % n2
    case _:
        print("Operação inválida!")

if res is not None:
    print(f"{n1} {op} {n2} = {res}")
