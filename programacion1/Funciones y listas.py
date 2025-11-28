'''FUNCIONES y LISTAS




Ejercicio 5: Dadas las siguientes listas:
Nombres=["Ana","Luis","Juan","Sol","Roberto","Sonia","Ulises","Sofia","Maria","Pedro","Antonio", "Eugenia", "Soledad", "Mario", "Mariela"]
edades = [23,45,34,23,46,23,45,67,37,68,25,55,45,27,43]
Desarrollar una función que reciba por parámetro la lista de edades, busque a las personas de menor edad (puede ser más de una) y las retorne. El programa principal deberá mostrar nombre y edad de los menores.
Ejercicio 6: Analizar los datos del archivo listas_personas.py. Utilizando el archivo listas_personas.py. Importar los nombres a una lista. Realizar una función que muestre los mismos.
Ejercicio 7: Una startup desea analizar las estadísticas de los usuarios de su sitio de compras on-line recientemente lanzado al mercado para ello necesita un programa que le permita acceder a los datos relevados.
Realizar una función con el siguiente Menú de Opciones:
1-Importar listas
2-Listar los datos de los usuarios de México
3-Listar los nombre, mail y teléfono de los usuarios de Brasil
4-Listar los datos del/los usuario/s más joven/es
5-Obtener un promedio de edad de los usuarios
6-De los usuarios de Brasil, listar los datos del usuario de mayor edad
7-Listar los datos de los usuarios de México y Brasil cuyo código postal sea mayor a 8000
8-Listar nombre, mail y teléfono de los usuarios italianos mayores a 40 años.
Ejercicio 8: Crear una función para cada opción de menú.
Ejercicio 9: Desarrollar las funciones en una biblioteca.'''

from programacion1.FuncionesParaListas import *
from programacion1.listas_personas import *

#1) Ejercicio 1: Desarrollar una función que pida 10 nombres de manera secuencial, los guarde en una lista y la retorne. El programa principal debe invocar a la función y mostrar por pantalla el retorno.

'''lista_nombres = pedir_nombres()

for i in range(len(lista_nombres)):
    print(i,"Nombre:",lista_nombres[i])
    '''
    
    
#2)Ejercicio 2: Desarrollar una función que inicialice una lista de 10 números en 0, pida posición y número a guardar al usuario, lo guarde en una lista en la posición solicitada aleatoriamente y la retorne. El programa principal debe invocar a la función y mostrar por pantalla el retorno.


'''mi_lista = pedir_numeros()

for i in range(len(mi_lista)):
    print(mi_lista[i])'''
    

#3) Ejercicio 3: Desarrollar una función que pida 10 números dentro de un rango especificado, validar los números solicitados dentro de ese rango, guardar en una lista y retornarla. El programa principal debe invocar a la función y mostrar por pantalla el retorno.

'''mi_lista = pedir_10_numeros()

for i in range(len(mi_lista)):
    print(mi_lista[i])'''
    
#4)Ejercicio 4: Desarrollar una función que reciba por parámetro, una lista de números y un número especificado. La misma debe buscar el número especificado en la lista y retornar “True” si existe.

'''lista_de_numeros = [1, 2, 3, 4, 5]
for i in range(1):
    print("El resultado es:",cuatro(lista_de_numeros))'''








#5)Ejercicio 5: Dadas las siguientes listas:
#Desarrollar una función que reciba por parámetro la lista de edades, busque a las personas de menor edad (puede ser más de una) y las retorne. El programa principal deberá mostrar nombre y edad de los menores.
'''Nombres=["Ana","Luis","Juan","Sol","Roberto","Sonia","Ulises","Sofia","Maria","Pedro","Antonio", "Eugenia", "Soledad", "Mario", "Mariela"]
edades = [23,45,34,23,46,23,45,67,37,68,25,55,45,27,43]

def menor_edad(edades:list):
    edad_minima = 23
    menores = []
    for i in range(len(edades)):
        if edades[i] == edad_minima:
            menores(Nombres[i])
    return menores


lista_menores = menor_edad(edades)

print(lista_menores)'''

# Ejercicio 6: Analizar los datos del archivo listas_personas.py. Utilizando el archivo
# listas_personas.py. Importar los nombres a una lista. Realizar una función que
# muestre los mismos.
      
'''mostrar_nombres(nombres)'''

# Ejercicio 7: Una startup desea analizar las estadísticas de los usuarios de su sitio de
# compras on-line recientemente lanzado al mercado para ello necesita un programa
# que le permita acceder a los datos relevados.
# Realizar una función con el siguiente Menú de Opciones:
# 1-Importar listas
# 2-Listar los datos de los usuarios de México
# 3-Listar los nombre, mail y teléfono de los usuarios de Brasil
# 4-Listar los datos del/los usuario/s más joven/es
# 5-Obtener un promedio de edad de los usuarios
# 6-De los usuarios de Brasil, listar los datos del usuario de mayor edad
# 7-Listar los datos de los usuarios de México y Brasil cuyo código postal
# sea mayor a 8000
# 8-Listar nombre, mail y teléfono de los usuarios italianos mayores a 40
# años.

def menu():
    
    bandera = False
    
    while True:
        print("MENÚ DE OPCIONES")
        print("1 - Importar listas")
        print("2 - Listar datos usuarios de México")
        print("3 - Listar nombre, mail y teléfono de Brasil")
        print("4 - Listar usuario/s más joven/es")
        print("5 - Promedio de edad")
        print("6 - Usuario de Brasil de mayor edad")
        print("7 - Usuarios de México y Brasil con codigo postal > 8000")
        print("8 - Italianos mayores de 40 (nombre, mail, tel)")
        print("9 - Salir")
        
        opcion = input("Elije una opcion:")

        if opcion == "1":
            bandera = True #falta importar las listas  
            print("Listas importadas correctamente")
            
        elif opcion == "2":
            if bandera== True:
                for i in range(len(country)):
                    if country[i] == "Mexico":
                        print(nombres[i], telefonos[i], mails[i], address[i], postalZip[i], region[i], country[i], edades[i])
            else:
                print("ERROR. Primero tenes que importar las listas ")
                    
        elif opcion == "3":
            if bandera == True:
                for i in range(len(country)):
                    if country[i] == "Brazil":
                        print(nombres[i], mails[i], telefonos[i])
            else:
                print("ERROR. Primero tenes que importar las listas ") 
                    
        elif opcion == "4":
            if bandera == True:
                edad_menor = edades[0]
                for i in range(len(edades)):
                    if edades[i] < edad_menor:
                        edad_menor = edades[i]
                print("Lista usuario/s mas joven/es:")
                for i in range(len(edades)):
                    if edades[i] == edad_menor:
                        print(nombres[i], edades[i])#AGREGAR TODA LA LISTA
            else:
                print("ERROR. Primero tenes que importar las listas ")        
                    
        elif opcion == "5":
            if bandera == True:
                suma = 0
                for i in range(len(edades)):
                    suma = suma + edades[i]
                promedio = suma / len(edades)
                print("El promedio de edad es: ",promedio)
            
            else:
                print("ERROR. Primero tenes que importar las listas ")
        
        elif opcion == "6":
            if bandera == True:
                edad_mayor = edades[0]
                for i in range(len(country)):
                    if country[i] == "Brazil":
                        if edades[i] > edad_mayor:
                            edad_mayor = edades[i]
                print("Usuario/s de brazil mas joven/es: ")
                for i in range(len(country)):
                    if (edades[i] == edad_mayor) and (country[i] == "Brazil"):
                        print(nombres[i], edades[i])#agregar toda la lista
                        
            else:
                print("ERROR. Primero tenes que importar las listas ")
                    
        elif opcion == "7":
            if bandera == True:
                for i in range(len(country)):
                        if (country[i] == "Mexico" or country[i] == "Brazil") and (postalZip[i] > 8000):
                                print(nombres[i], telefonos[i], mails[i], address[i], postalZip[i], region[i], country[i], edades[i])
                                
            else:
                print("ERROR. Primero tenes que importar las listas ")
                
        elif opcion == "8":
            if bandera == True:
                for i in range(len(country)):
                    if (country[i] == "Italy") and (edades[i] > 40):
                        print(nombres[i], mails[i], telefonos[i])
                        
            else:
                print("ERROR. Primero tenes que importar las listas ")
                    
        elif opcion == "9":
            print("Programa finalizado")
            break
                                            
                    
menu()
                            
                    
            
