lat = float(input())
long = float(input())

coord = (lat, long)
print(f"Coordenada: {coord}")

if 0 < lat <= 90:
    h_lat = "Norte"
elif -90 <= lat < 0:
    h_lat = "Sul"
elif lat == 0:
    h_lat = "Linha do Equador"

if 0 < long < 180:
    h_long = "Leste"
elif -180 < long < 0:
    h_long = "Oeste"
elif long == 0:
    h_long = "Meridiano de Greenwich"
elif long == 180 or long == -180:
    h_long = "Antimeridiano"

print(f"Hemisfério: {h_lat} e {h_long}")
