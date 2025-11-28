from programacion1.listas_personas import *

#1)
def pedir_nombres():
    nombres = [""] * 10
    
    for i in range(len(nombres)):
        nombres[i] = input("Ingrese su nombre: ")
        
    return nombres



#2)
def pedir_numeros():
    lista_de_numeros = [0]*10
    respuesta = "s"
    while respuesta == "s":
        posicion = int(input("Ingrese la posicion(0 a 9): "))
        numero = int(input("Ingrese el numero a guardar: "))
        
        lista_de_numeros[posicion] = numero
        respuesta = input("Desea continuar? s/n ")

    
    return lista_de_numeros

#3)
def pedir_10_numeros():
    lista_de_10_numeros = [0] * 10
    desde = int(input("Ingrese desde que valor: "))
    hasta = int(input("Ingrese hasta que valor: "))
    
    for i in range(10):
        numero = int(input("Ingrese numero: "))
        while numero < desde or numero > hasta:
            numero = int(input("Error, numero invalido. Ingrese otro numero: "))
        lista_de_10_numeros[i] = numero
    
    
    return lista_de_10_numeros

#4)

def cuatro(lista_de_numeros:list)->bool:
    numero_especificado = 3
    for i in range(len(lista_de_numeros)):
        if i+1 == numero_especificado:
            return True
    return False
#5)



#6)

def mostrar_nombres(lista:list):
    print("Lista de nombres: ")
    for i in range(len(lista)):
        print(lista[i])
        
#7)

