import csv

def CalcularPuntos(ganados, empatados):
    return ganados * 3 + empatados

def liderTabla(equipos):
    nombres = list(equipos.keys())
    for i in range(len(nombres)):
        for j in range(i + 1, len(nombres)):
            puntos_i = CalcularPuntos(equipos[nombres[i]]["ganados"], equipos[nombres[i]]["empatados"])
            puntos_j = CalcularPuntos(equipos[nombres[j]]["ganados"], equipos[nombres[j]]["empatados"])
            if puntos_i < puntos_j:
                nombres[i], nombres[j] = nombres[j], nombres[i]
    
    tablaPosiciones = {}
    for nombre in nombres:
        tablaPosiciones[nombre] = equipos[nombre]
    return tablaPosiciones



dictEquipos = {}
with open("input/equiposChampions.csv", "r") as archivo:
    lector = csv.DictReader(archivo)
    for fila in lector:
        dictEquipos[fila["equipo"]] = {
            "ganados": int(fila["ganados"]),
            "empatados": int(fila["empatados"]),
            "perdidos": int(fila["perdidos"]),
            "goles_favor": int(fila["goles_favor"]),
            "goles_contra": int(fila["goles_contra"])
        }

for equipo in dictEquipos:
    dictEquipos[equipo]["puntos"] = CalcularPuntos(dictEquipos[equipo]["ganados"], dictEquipos[equipo]["empatados"])
    dictEquipos[equipo]["diferencia_goles"] = dictEquipos[equipo]["goles_favor"] - dictEquipos[equipo]["goles_contra"]

dictEquipos = liderTabla(dictEquipos)

with open("output/equiposSalida.csv", "w", newline="") as archivo:
    escritor = csv.writer(archivo)
    escritor.writerow(["nombre", "ganados", "empatados", "perdidos", "goles_favor", "goles_contra", "puntos", "diferencia_goles"])
    for key, value in dictEquipos.items():
        escritor.writerow([key, value["ganados"], value["empatados"], value["perdidos"], value["goles_favor"], value["goles_contra"], value["puntos"], value["diferencia_goles"]])

print("Tabla de posiciones:")
for key, value in dictEquipos.items():
    print(key, "-", value["puntos"], "puntos")
print("\n ¡el ganador es!:  \n")
print(list(dictEquipos.keys())[0])
