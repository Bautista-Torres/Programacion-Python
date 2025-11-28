from programacion1.funcionesParaOdenamiento import *


# Ejercicio 1: Dadas las siguientes listas:
'''Nombres = ["Ana","Luis","Juan","Sol","Roberto","Sonia","Ulises","Sofia","Maria","Pedro","Antonio", "Eugenia", "Soledad", "Mario", "Mariela"]
edades = [23,45,34,23,46,23,45,67,37,68,25,55,45,27,43]'''

# Desarrollar una función que realice el ordenamiento de las listas por nombre de
# manera ascendente.
             
'''ordenar_ascendente_nombres(Nombres,edades)

for i in range(len(Nombres)):
    print(Nombres[i],edades[i])'''
    
        
# Ejercicio 2: Dadas las siguientes listas:
'''Nombres = ["Matematica","Investigacion Operativa","Ingles","Literatura","CienciasSociales","Computacion","Ingles","Algebra","Contabilidad","Artistica", "Algoritmos", "Base de Datos", "Ergonomia", "Naturaleza"]
Puntos = [100,98,56,25,87,38,64,42,28,91,66,35,49,57,98]'''

# Desarrollar una función que realice el ordenamiento de las listas por nombre de
# manera ascendente, si el nombre es el mismo, debe ordenar por puntos de manera
# descendente.

'''ascendente_nombres2(Nombres, Puntos)

for i in range(len(Nombres)):
    print(Nombres[i], Puntos[i])'''
    
#Ejercicio 3: Dadas las siguientes listas:
# Estudiantes = ["Ana","Luis","Juan","Sol","Roberto","Sonia","María","Sofia","Maria","Pedro","Antonio", "Eugenia", "Soledad", "Mario", "María"]
# Apellidos = ["Sosa","Gutierrez","Alsina","Martinez","Sosa","Ramirez","Perez","Lopez","Arregui","Mitre","Andrade","Loza","Antares","Roca","Perez"]
# Nota = [8,4,9,10,8,6,4,8,7,5,6,7,10,4,8]
# Desarrollar una función que realice el ordenamiento de las listas por apellido de
# manera ascendente, si el apellido es el mismo, debe ordenar por nombre de manera
# ascendente, si el nombre también es el mismo, debe ordenar por nota de manera
# descendente.

Estudiantes = ["Ana","Luis","Juan","Sol","Roberto","Sonia","María","Sofia","Maria","Pedro","Antonio", "Eugenia", "Soledad", "Mario", "María"]
Apellidos = ["Sosa","Gutierrez","Alsina","Martinez","Sosa","Ramirez","Perez","Lopez","Arregui","Mitre","Andrade","Loza","Antares","Roca","Perez"]
Nota = [8,4,9,10,8,6,4,8,7,5,6,7,10,4,8]

def ascendente_apellidos():
    for i in range(len(Apellidos)-1):
        for j in range(i+1,len(Apellidos)):
            if(Apellidos[i] > Apellidos[j]) or (Apellidos[i] == Apellidos[j] and Estudiantes[i] > Estudiantes[j]) or (Apellidos[i] == Apellidos[j] and Estudiantes[i] > Estudiantes[j] and Nota[i] < Nota[j]):
                #swapeo los apellidos de forma ascendente
                aux = Apellidos[i]
                Apellidos[i] = Apellidos[j]
                Apellidos[j] = aux
                
                aux2 = Estudiantes[i]
                Estudiantes[i] = Estudiantes[j]
                Estudiantes[j] = aux2
                
                aux3 = Nota[i]
                Nota[i] = Nota[j]
                Nota[j] = aux3
                
    return Apellidos, Estudiantes, Nota

lista3, Estudiantes ,Nota= ascendente_apellidos()

for i in range(len(lista3)):
    print(lista3[i], Estudiantes[i], Nota[i])