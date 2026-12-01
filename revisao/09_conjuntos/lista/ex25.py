n = int(input())

distintos = set()
for i in range(n):
    (x, y) = list(map(int, input().split()))
    distintos.add(
        (x, y),
    )

print(f"Pontos distintos: {len(distintos)}")
print(sorted(distintos))
