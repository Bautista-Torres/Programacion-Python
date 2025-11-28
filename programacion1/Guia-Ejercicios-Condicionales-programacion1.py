##A partir del ingreso de la altura en centímetros de un jugador de baloncesto, el programa deberá determinar la posición del jugador en la cancha, considerando los siguientes parámetros:
# Menos de 160 cm: Base
# Entre 160 cm y 179 cm: Escolta
# Entre 180 cm y 199 cm: Alero
# 200 cm o más: Ala-Pívot o Pívot


# altura = float(input("Ingrese su altura en centimetros: "))
# posicionBase = "Base" 
# posicionEscolta = "Escolta"
# posicionAlero = "Alero"
# posicionAla_Pivot = "Ala-Pivot o Pivot"

# if altura < 160:
#     print(posicionBase)
    
# elif altura < 180:
#     print(posicionEscolta)
    
# elif altura < 200:
#     print(posicionAlero) 

# else:
#     print(posicionAla_Pivot)
    


##Calcular una nota aleatoria entre el 1 y el 10 inclusive, para luego mostrar un mensaje según el valor:
# 6, 7, 8, 9 y 10  ---> Promoción directa, la nota es ...
# 4 y 5                ---> Aprobado, la nota es ...
# 1, 2 y 3            ---> Desaprobado, la nota es ...

# nota = int(input("Ingrese nota del 1 al 10: "))
# promocion = "Promocion directa la nota es"
# aprobado = "Aprobado, la nota es"
# desaprobado = "Desaprobado, la nota es"

# if nota >=6:
#     print(promocion,nota)
# elif nota >=4:
#     print(aprobado,nota)
# else:
#     print(desaprobado,nota)


# Una agencia de viajes nos pide informar si hacemos viajes a lugares según la estación del año. 
# En caso de hacerlo mostrar por print  el mensaje “Se viaja”, caso contrario mostrar “No se viaja”. 
# Si es invierno: solo se viaja a Bariloche.
# Si es verano: se viaja a Mar del plata y Cataratas.
# Si es otoño: se viaja a todos los lugares.
# Si es primavera: se viaja a todos los lugares menos Bariloche.


estacionDelAño = input("Ingrese estacion del año: ")

match estacionDelAño:
    case "invierno":
        print("Solo se viaja a Bariloche")
    case "verano":
        print("Se viaja a Mar del plata y Cataratas")
    case "otoño":
        print("Se viaja a todos los lugares")
    case _:
        print("Se viaja a todos los lugares menos Bariloche")
