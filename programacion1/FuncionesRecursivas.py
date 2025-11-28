from programacion1.FuncionesParaRecusivas import *

#1)Realizar una función recursiva que calcule la suma de los primeros números naturales

'''numero = int(input("Ingrese numero: "))

print("la suma es",sumar_naturales(numero))'''

#2)Realizar una función recursiva que calcule la potencia de un número:

def calcular_potencia(base:int, exponente:int)->int:
    if exponente == 0:
        return 1
    elif exponente == 1:
        return base
    else:
        return base * calcular_potencia(base,exponente-1)
    
    
base = int(input("Ingrese un numero: "))
exponente = int(input("Ingrese exponente: "))

print("El resultado es:",calcular_potencia(base,exponente))