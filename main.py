import numpy as np
import matplotlib.pyplot as plt

equipos = np.genfromtxt(
    "equiposChampions.csv",
    delimiter=";",
    skip_header=1,
    usecols=0,
    dtype=str,
    encoding="cp1252"
)

datos = np.genfromtxt(
    "equiposChampions.csv",
    delimiter=";",
    skip_header=1,
    usecols=(2, 3, 4, 5, 6),
    dtype=int,
    encoding="cp1252"
)

print(equipos)
print(datos)

puntos = datos[:, 0] * 3 + datos[:, 1]

diferencia_goles = datos[:, 3] - datos[:, 4]

print("Puntos:")
print(puntos)

print("Diferencia de goles:")
print(diferencia_goles)

tabla = np.column_stack((puntos, diferencia_goles))

np.savetxt(
    "tabla_posiciones.csv",
    tabla,
    delimiter=",",
    fmt="%d",
    header="Puntos,Diferencia de goles",
    comments=""
)
plt.bar(equipos, puntos)

plt.title("Puntos por equipo - Champions League")
plt.xlabel("Equipos")
plt.ylabel("Puntos")

plt.xticks(rotation=90)

plt.savefig("grafica_puntos.png", dpi=300, bbox_inches="tight")

plt.show()