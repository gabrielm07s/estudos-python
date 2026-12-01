numeros = set(map(int, input().split()))
num = int(input())

if num in numeros:
    print("Pertence")
else:
    print("Não pertece")
