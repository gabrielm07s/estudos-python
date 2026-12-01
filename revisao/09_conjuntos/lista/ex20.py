frase = input().lower()

for p in "!?.@#$%*()":
    frase = frase.replace(p, "")

frase = frase.split()

print(sorted(set(frase)))
print(f"Total: {len(set(frase))}")
