#FUNCIONES

#Ejercicio 3-1: Crear una función que muestre por pantalla el número que recibe como parámetro.

def mostrar(numero:int):
    print(numero) 

numero = int(input("Ingrese numero: "))

mostrar(numero)


#Ejercicio 3-2: Crear una función que pida el ingreso de un número y lo retorne.

def pedir():
    numero2 = int(input("Ingrese numero: "))
    return numero2


print(pedir())


#Ejercicio 3-3: Crear una función que permita determinar si un número es par o no. La función retorna “True” en caso afirmativo y “False en caso contrario.
#Probar en el programa principal realizando la invocación o llamada.

def par_o_impar(numero3:int) -> bool:
    if numero3 % 2 == 0:
        return True
    else:
        return False

numero3 = int(input("Ingrese numero: "))

print(par_o_impar(numero3))


#Ejercicio 3-4: Especializar la función del punto 3.1 y 3.2 para que valide el número en un rango determinado pasado por parámetro “desde”-“hasta”.

def pedir_rango(desde,hasta):
    numero4 = int("Ingrese numero desde: ",desde,"Ingrese hasta",hasta)
    print(numero4)
    
numero4 = int(input("Ingrese numero: "))