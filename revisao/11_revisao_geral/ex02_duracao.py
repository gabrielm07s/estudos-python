tempo = int(input("Segundos: "))

dias = tempo // 86400
resto = tempo % 86400
horas = resto // 3600
resto %= 3600
minutos = resto // 60
resto %= 60
segundos = resto

print(f"{dias}d {horas:02d}h {minutos:02d}m {segundos:02d}s")
