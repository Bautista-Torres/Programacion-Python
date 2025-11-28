'''Funciones Parte II'''

from programacion1.FuncionesParaParte2 import *


#1)Escribir una función que calcule el área de un rectángulo. La función recibe la base y la altura y retorna el área.

'''
base = int(input("Ingrese numero: "))
altura = int(input("Ingrese un numero: "))

print("El resultado es:",calculador_area(base,altura)) '''

#2) Escribe una función que calcule el área de un círculo. La función debe recibir el radio como parámetro y devolver el área.
# area = PY * r**2

'''radio = float(input("Ingrese radio: "))

print("El area es:",area_circulo(radio))'''

#3) Crea una función que verifique si un número dado es par o impar. La función debe imprimir un mensaje indicando si el número es par o impar.

'''numero = int(input("Ingrese un numero: "))

par_o_impar(numero)'''

#4)Crea una función que verifique si un número dado es par o impar. La función retorna True si el número es par, False en caso contrario.

'''numero = int(input("Ingrese un numero: "))
    
print(par_o_impar2(numero))'''

#5)Define una función que encuentre el máximo de tres números. La función debe aceptar tres argumentos y devolver el número más grande.

'''numero = int(input("Ingrese un numero: "))
numero2 = int(input("Ingrese otro numero: "))
numero3 = int(input("Ingrese otro numero: "))
    
print("El mayor es:",numero_maximo(numero,numero2,numero3))'''

#6)Diseña una función que calcule la potencia de un número. La función debe recibir la base y el exponente como argumentos y devolver el resultado.

'''base = int(input("Ingrese base: "))
exponente = int(input("Ingrese exponente: "))

print("El resultado es",potencia(base,exponente))'''

#7)Crear una función que reciba un número y retorne True si el número es primo, False en caso contrario.

'''numero = int(input("Ingrese numero: "))
 
print(primo_o_no(numero))'''

#8)Crear una función que (utilizando la función del punto 11 de la guía de For), muestre todos los números primos comprendidos entre entre la unidad y un número ingresado como parámetro. La función retorna la cantidad de números primos encontrados.
            
'''numero = int(input("Ingrese numero: "))

print("La cantidad de primos son",cantidad_primo(numero))'''

#9)Crear una función que imprima la tabla de multiplicar de un número recibido como parámetro. La función debe aceptar parámetros opcionales (inicio y fin) para definir el rango de multiplicación. Por defecto es del 1 al 10.

'''numero = int(input("Ingrese numero: "))
resultado = 0
inicio = 1
fin = 10
    
multiplicar(numero,inicio,fin)'''

#10)Crear una función que le solicite al usuario el ingreso de un número entero y lo retorne.

''' 
print("El numero es:",entero())'''

#11)Crear una función que le solicite al usuario el ingreso de un número flotante y lo retorne.

'''
print("El numero es:",flotante())'''

#12)Crear una función que le solicite al usuario el ingreso de una cadena y la retorne.

'''usuario = input("")

print("La funcion retorno:",texto(usuario))'''

#13)Especializar las funciones del punto 10, 11, 12 para hacerlas reutilizables. Agregar validaciones.


numero10 = entero()

while type("INGRESE NUMERO") != int:
    numero10 = int(input("ERROR. Ingrese un numero entero: "))
    

print("El numero es:",numero10)

