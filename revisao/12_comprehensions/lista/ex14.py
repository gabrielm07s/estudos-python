n = int(input())
divisores = [i for i in range(1, n + 1) if n % i == 0]
print(divisores)
