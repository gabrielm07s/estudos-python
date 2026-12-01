matriz = [[linha for linha in map(int, input().split())] for _ in range(2)]
print([elemento for linha in matriz for elemento in linha])
