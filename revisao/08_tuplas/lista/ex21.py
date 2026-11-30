def estatisticas(numeros):
    return (
        min(numeros),
        max(numeros),
        sum(numeros) / len(numeros),
    )


numeros = tuple(map(int, input().split()))
menor, maior, media = estatisticas(numeros)

print(f"Menor: {menor:.0f}")
print(f"Maior: {maior:.0f}")
print(f"Média: {media:.1f}")
