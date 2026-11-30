peso = float(input("Peso (kg): "))
altura = float(input("Altura (m): "))

if peso <= 0 or altura <= 0:
    raise SystemExit("Dados inválidos")

imc = peso / (altura**2)
print(f"IMC: {imc:.1f} -", end=" ")

if 0 < imc < 18.5:
    print("Abaixo do peso")
elif imc < 25:
    print("Normal")
elif imc < 30:
    print("Sobrepeso")
else:
    print("Obesidade")
