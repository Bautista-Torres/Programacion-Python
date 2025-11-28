jugadores = [
    {"nombre": "Ana", "edad": 43, "puntos": [10,12,14]},
    {"nombre": "Juan", "edad": 32, "puntos": [12,10,11]},
    {"nombre": "Pedro", "edad": 28, "puntos": [9,15,11]},
    {"nombre": "Sol", "edad": 31, "puntos": [11,8,15]}
]

#Determinar quienes son los jugadores con menos de 10 puntos en algún juego. Mostrar su nombre
#Determinar quienes son los jugadores con menos de 10 puntos en algún juego. Mostrar su/sus nombre/s

print("Jugadores con menos de 10 puntos en algún juego:")

for i in range(len(jugadores)):
    for j in range(len(jugadores[i]["puntos"])):
        if jugadores[i]["puntos"][j] < 10:
            print(jugadores[i]["nombre"])
            break 


