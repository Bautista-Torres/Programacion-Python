#1. Mostrar los números ascendentes desde el 1 al 10

'''
for i in range(10):
    print("numero",i+1)    
'''

#2. Mostrar los números descendentes desde el 10 al 1

'''
for i in range(10,0,-1):
    print("numero",i)
'''

#3. Ingresar un número. Mostrar los números desde 0 hasta el número ingresado.

'''
numero = int(input("Ingrese numero "))

if numero > 0:
    for i in range(0 ,(numero + 1),1):
        print("numero: ",i)
else:
    for i in range(0,(numero - 1),-1):
        print("numero:",i)
'''

#4. Ingresar un número y mostrar la tabla de multiplicar de ese número. Por ejemplo si se ingresa el numero 5:
#5 x 0 = 0
#5 x 1 = 5
#5 x 2 = 10
#5 x 3 = 15 …

'''
numero = int(input("Ingrese numero: "))
multiplicacion = 0

for i in range(11):
    multiplicacion = numero * i
    print(numero,"X",i,"=",multiplicacion) 
'''

#5. Se ingresan un máximo de 10 números o hasta que el usuario ingrese el número 0. Mostrar la suma y el promedio de todos los números.

'''
suma = 0
contador = 0
promedio = 0

for i in range(0,11):
    
    numero = int(input("Ingrese un numero: "))
    
    if numero == 0:
        break
    else:
        suma += numero
        contador += 1
        
if contador > 0:
    promedio = (suma / contador)
    print("La suma de sus numeros es",suma)
    print("El promedio de sus  numeros es: ",promedio)
'''

#6. Imprimir los números múltiplos de 3 entre el 1 y el 10 (*)

'''
for i in range(1,11):
    
    if i % 3 == 0:
        print(i)
'''

#7. Mostrar los números pares que hay desde la unidad hasta el número 50 (*)

'''
for i in range(51):
    if i % 2 == 0:
        print(i)
'''
     
#8. Realizar un programa que permita mostrar una pirámide de números. Por ejemplo: si se ingresa el numero 5, la salida del programa será la siguiente:

'''
numero = int(input("Ingrese numero: "))

for i in range(1,numero+1):
    for j in range(1,i+1):
        print(j, end="")
    print("")
'''

#9. Ingresar un número. Mostrar todos los divisores que hay desde el 1 hasta el número ingresado. Mostrar la cantidad de divisores encontrados.

'''
numero = int(input("Ingrese un numero: "))
contador = 0

for i in range(1,numero+1):
    if numero % i == 0:
        print("El divisor es",i)
        contador += 1
        
print("En total son",contador,"divisores de",numero)
'''

#10.Ingresar un número. Determinar si el número es primo o no.

'''
numero = int(input("Ingrese un numero "))

if numero < 2:
    print("El numero",numero,"no es primo")
else:
    for i in range(2,numero):
        if numero % i == 0:
            print("El numero",numero,"no es primo")
            break
    else:
        print("El numero",numero,"es primo")
'''

#11.Ingresar un número. Mostrar cada número primo que hay entre el 1 y el número ingresado. Informar cuántos números primos se encontraron.

'''
numero = int(input("Ingrese un numero: "))
contador = 0

for i in range(2, numero + 1):
    for j in range(2,i):
        if i % j == 0:
            break
    else:
        print(i)
        contador += 1

print("Se encontraron",contador,"numero primos")
'''