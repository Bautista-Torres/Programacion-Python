# EJERCICIO 1:
# Pedir el nombre y el sueldo, incrementarle un 10% e informar el aumento de su
# sueldo para esa persona.

# nombre = input("Ingrese nombre: ")
# sueldo = float(input("Ingrese su sueldo: "))
# aumentoDeSueldo = sueldo + (sueldo * 0.10)

# print ("Su sueldo con el incremento del 10% es ",aumentoDeSueldo)




# EJERCICIO 2:
# Pedir una edad. Informar si la persona es mayor de edad (más de 18 años),
# adolescente (entre 13 y 17 años) o niño (menor a 13 años).

# edad = int(input("Ingrese su edad: "))

# if edad<=13:
#     print("Es menor de edad")

# elif edad <=17:
#     print("Es adolescente")

# else:
#     print("Mayor de edad")




# EJERCICIO 3:
# Ingresar 5 números enteros, distintos de cero.
# Informar:
# a. Cantidad de pares e impares.
# b. El menor número ingresado.
# c. De los pares el mayor número ingresado.
# d. Suma de los positivos.
# e. Producto de los negativos.

'''
cantidad_de_pares = 0
cantidad_de_impares = 0
mayorPar = 0
sumaDePositivos = 0
productoNegativos = 1
menor = 0
i = 0

while i<5:
    numero = int(input("Ingrese numero "))
    if numero % 2 == 0:
        cantidad_de_pares+=1
        if i == 0:
            mayorPar = numero
        else:
            if numero > mayorPar:
                mayorPar = numero
                
        
    else:
        cantidad_de_impares+=1
        
    if i == 0:
        menor = numero
        
    else:
        if numero < menor:
            menor = numero
            
    if numero > 0:
        sumaDePositivos += numero
    else:
        productoNegativos *= numero     
    i+=1

    
        
print("La cantidad de numeros impares es",cantidad_de_impares)
print("La cantidad de numeros pares es",cantidad_de_pares)
print("El numero menor ingresado es ",menor)
print("El mayor numero par es", mayorPar)
print("La suma de los positivos es",sumaDePositivos)
print("El producto de los negativos es", productoNegativos)
'''



# Ejercicio 4:
# Pedir una edad y un estado civil, si la edad es menor a 18 años y el estado civil
# distinto a "Soltero", mostrar el siguiente mensaje: 'Es muy pequeño para NO
# ser soltero.'

# edad = int(input("Ingrese su edad: "))
# estado_civil = input("Ingrese su estado civil: ")

# if edad <18 and estado_civil != "soltero":
#     print("Es muy pequeño para NO ser soltero")



# Ejercicio 5:
# Una agencia de viajes debe sacar las tarifas de los viajes , se cobra $15.000
# por cada estadía como base, se pide el ingreso de una estación del
# año(Invierno/Verano/Otoño/Primavera) y localidad(Bariloche/Cataratas/Mar del
# Plata/Córdoba) para vacacionar para poder calcular el precio final:
# -en Invierno: Bariloche tiene un aumento del 20% Cataratas y Córdoba tiene un
# descuento del 10% Mar del Plata tiene un descuento del 20%
# -en Verano: Bariloche tiene un descuento del 20% Cataratas y Córdoba tiene
# un aumento del 10% Mar del Plata tiene un aumento del 20%
# -en Otoño y Primavera: Bariloche tiene un aumento del 10% Cataratas tiene un
# aumento del 10% Mar del Plata tiene un aumento del 10% y Córdoba tiene el
# precio sin descuento.
# Validar el ingreso de datos

'''
estadiaBase = 15000
estadiaBaseFinal = 0
estacionDelAño = input("Ingrese la estacion del año: ")

while estacionDelAño != "Invierno" and estacionDelAño != "Verano" and estacionDelAño != "Primavera" and estacionDelAño != "Otoño":
    estacionDelAño = input("Error. Ingrese estacion del año correcta: ")
    
localidad = input("Ingrese localidad: ")

while localidad != "Bariloche" and localidad != "Cataratas" and localidad != "Mar del Plata" and localidad != "Cordoba":
    localidad = input("Error. Ingrese localidad correcta: ")

if estacionDelAño == "Invierno":
    if localidad == "Bariloche":
        estadiaBaseFinal = estadiaBase + (estadiaBase*0.20)
    elif localidad == "Cataratas" or localidad == "Cordoba":
        estadiaBaseFinal = estadiaBase - (estadiaBase*0.10)
    else:
        estadiaBaseFinal = estadiaBase - (estadiaBase*0.20)
        
        
elif estacionDelAño == "Verano":
    if localidad == "Bariloche":
        estadiaBaseFinal = estadiaBase - (estadiaBase*0.20)  
    elif localidad == "Cataratas" or localidad == "Cordoba":
        estadiaBaseFinal = estadiaBase + (estadiaBase*0.10)
    else:
        estadiaBaseFinal = estadiaBase + (estadiaBase*0.20)
        
        
elif estacionDelAño == "Otoño" or estacionDelAño == "Primavera":
    if localidad == "Bariloche" or localidad == "Cataratas" or localidad == "Mar del Plata":
        estadiaBaseFinal = estadiaBase + (estadiaBase*0.10)
    else:
        print("El valor de la estadia es",estadiaBase)
        
print("El valor de la estadia es",estadiaBaseFinal)
'''