jugadores = int(input("Ingrese la cantidad de jugadores: "))
primerPunto = 0
menorEdad = 99999
nombreMenorEdad = ""
categoriaMenorEdad = ""
cantidadDeJugadoresExpertos = 0
porcentaje = 0
cantidadDeJugadoresAvanzados = 0
edadAvanzado = 0
promedio = 0
saquePlano = 0
saqueLiftado = 0
saqueCortado = 0

for i in range(jugadores):
    nombre = input("Ingrese su nombre: ")

    edad = int(input("Ingrese su edad "))
    while edad < 18:
        edad = int(input("Error. Ingrese su edad siendo mayor de edad: "))
        
    cantidadDePuntos = int(input("Ingrese la cantidad de puntos: "))
    while cantidadDePuntos <= 0 or cantidadDePuntos > 60:
        cantidadDePuntos = int(input("Error. Ingrese un numero positivo hasta el 60: "))
        
    numeroDePartidosGanados = int(input("Ingrese el numero de partidos ganados: "))
    while numeroDePartidosGanados <= 0 or numeroDePartidosGanados > 35:
        numeroDePartidosGanados = int(input("Error. Ingrese un numero hasta el 35: "))
        
    tipoDeSaque = input("Ingrese tipo de saque (plano, liftado, cortado): ")
    while tipoDeSaque != "plano" and tipoDeSaque != "liftado" and tipoDeSaque != "cortado":
        tipoDeSaque = input("Error. Ingrese tipo de saque (plano, liftado, cortado): ")
        
    categoria = input("Ingrese su categoria (elite, experto, avanzado): ")
    while categoria != "elite" and categoria != "experto" and categoria != "avanzado":
        categoria = input("Error. Ingrese su categoria (elite, experto, avanzado): ")
    
    if categoria == "elite" and tipoDeSaque == "plano" and (edad > 19 and edad <= 25):
        primerPunto += 1
        
    if (edad < menorEdad) and (cantidadDePuntos > 50):
        menorEdad = edad
        nombreMenorEdad = nombre
        categoriaMenorEdad = categoria
    
    if categoria == "experto":
        cantidadDeJugadoresExpertos += 1
    
    if categoria == "avanzado":
        edadAvanzado += edad
        cantidadDeJugadoresAvanzados += 1
        
    if categoria == "elite":
        if tipoDeSaque == "plano":
            saquePlano += 1
        elif tipoDeSaque == "liftado":
            saqueLiftado += 1
        else:
            saqueCortado += 1
    
    i += 1

porcentaje = (cantidadDeJugadoresExpertos * 100) / i

if cantidadDeJugadoresAvanzados > 0:
    promedio  = (edadAvanzado / cantidadDeJugadoresAvanzados)
else:
    promedio = 0 
    
#5)Determinar el tipo de saque mas usado por los jugadores, cuya categoria sea "elite"
if (saquePlano >= saqueLiftado) and (saquePlano >= saqueCortado):
    print("El saque más usado es el plano")
elif (saqueLiftado >= saquePlano) and (saqueLiftado >= saqueCortado):
    print("El saque más usado es el liftado")
else:
    print("El saque más usado es el cortado")

  
#1-Cantidad de jugadores de la categoria "elite" con tipo de saque "plano", cuya edad este entre 19 y 25 años inclusive
print("La cantidad de jugadores son:",primerPunto)

#2)Nombre y categoria del jugador de menor edad con mas de 50 puntos.
print("El nombre es",nombreMenorEdad,"y su categoria es",categoriaMenorEdad)

#3)Porcentaje de jugadores de categoria "experto"
print("El porcentaje es del",int(porcentaje),"%")

#4)Mostrar el promedio de edad de los jugadores cuya categoria es "avanzado"
print("El promedio es de",int(promedio))
