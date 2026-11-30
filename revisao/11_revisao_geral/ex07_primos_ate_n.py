n = int(input("Digite um número n: "))
primos = 0

for i in range(2, n):
    divisores = 0
    for j in range(2, i):
        if i % j == 0:
            divisores += 1
    if divisores == 0:
        primos += 1
        print(i, end=" ")
print(f"\n{primos} primo(s) até {n}")
