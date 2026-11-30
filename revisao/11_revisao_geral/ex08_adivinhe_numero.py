from random import randint

num_secreto = randint(1, 50)

tentativas = 3
palpites = 0

while palpites <= tentativas - 1:
    num = int(input(f"Palpite {palpites + 1}/{tentativas}: "))
    palpites += 1

    if num == num_secreto:
        print("Você acertou!")
        break
    elif num < num_secreto:
        print(" O número secreto é maior")
    else:
        print(" O número secreto é menor")

    if palpites == tentativas:
        print(f"Fim das tentativas. O número era: {num_secreto}")
        break
