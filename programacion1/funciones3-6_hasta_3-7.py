'''Ejercicio 3-6: Realizar un programa que: asigne a la variable numero1 un valor
solicitado al usuario, valide el mismo entre 10 y 100, realice un descuento del 5% a
dicho valor a través de una función llamada realizarDescuento(). Mostrar el resultado
por pantalla. Atención: pueden reutilizarse funciones ya creadas.

'''

'''
def realizarDescuento(numero1:int)->int:
        
    descuento = numero1 - (numero1 *0.05)
    return descuento


numero1 = int(input("Ingrese numero: "))

while numero1 < 10 or numero1 >100:
    numero1 = int(input("Error. Ingrese un numero del 10 al 100: "))
    


print("El total es",realizarDescuento(numero1))
'''

'''Ejercicio 3-7: Realizar un programa que: asigne a las variables numero1 y numero2
los valores solicitados al usuario, valide los mismos entre 10 y 100, asigne a la
variable operacion el valor solicitado al usuario: 's'-sumar, 'r'-restar (validar),realice
la operación de dichos valores a través de una función. Mostrar el resultado por
pantalla.
'''

def sumar(numero1:int, numero2:int)->int:
    resultadoSumar = numero1 + numero2
    return resultadoSumar

def restar(numero1:int, numero2:int)->int:
    resultadoRestar = numero1 - numero2
    return resultadoRestar

numero1 = int(input("Ingrese numero: "))
numero2 = int(input("Ingrese otro numero: "))

while numero1 < 10 or numero1 > 100:
    numero1 = int(input("Error. Ingrese un numero del 10 al 100: "))

while numero2 < 10 or numero2 >100:
    numero2 = int(input("Error. Ingrese un numero del 10 al 100: "))
    
print("La suma es:",sumar(numero1,numero2))
print("La resta es:",restar(numero1,numero2))