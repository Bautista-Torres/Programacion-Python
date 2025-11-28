from programacion1.funcionesDiccionarios import *
from programacion1.estudiantes import *

'''Ejercicio 1: Se trabajará con el archivo estudiantes.py
Realizar una función con el siguiente Menú de Opciones:
1-Listar los alumnos por orden ascendente de apellido, si se repite,
ordenar por nombre. Mostrar legajo, nombre, apellido y edad
2-Obtener el promedio de notas para cada estudiante
3-Listar legajo, nombre, apellido y edad de los estudiantes que cursan el
programa de “Ingenieria en Informatica”
4-Obtener un promedio de edad de los estudiantes.
5-Informar el alumno con mayor promedio de notas. Mostrar nombre y
apellido
6-Listar nombre y apellido de los alumnos que forman el grupo “Club de
Informática” con sus respectivos promedios
7-Listar legajo, nombre, apellido y programas que cursan los alumnos
más jóvenes.
Ejercicio 2: Crear una función para cada opción de menú.
Ejercicio 3: Desarrollar las funciones en una biblioteca.
'''

#pasar los print del ma¡enu a una funcion

while True:
    
    mostrar_menu(estudiantes)
    
    opcion = int(input("Ingrese numero del 1 al 8 inclusive: "))
    opcion = validacion(opcion)
    
    if opcion == 1:
        print("Elejiste la opcion 1-Listar los alumnos por orden ascendente de apellido, si se repite, ordenar por nombre. Mostrar legajo, nombre, apellido y edad")
        print("//////////////////////")
        
        lista_alumno_ordenada_ascendente(estudiantes)
        mostrar_estudiantes(estudiantes)
        
        input("ENTER PARA CONTINUAR")
        
        
    if opcion == 2:
        print("Elejiste la opcion 2-Obtener el promedio de notas para cada estudiante")
        print("//////////////////////")
        
        lista_promedio = calcular_promedio_notas(estudiantes)
        mostrar_estudiantes(estudiantes, lista_promedio)
        
        input("ENTER PARA CONTINUAR")
        
    if opcion == 3:
        print("Elejiste la opcion 3-Listar legajo, nombre, apellido y edad de los estudiantes que cursan el programa de “Ingenieria en Informatica")
        print("//////////////////////")
        
        lista_estudiantes_ingenieria_en_informatica(estudiantes) 
        
        input("ENTER PARA CONTINUAR")
        
    if opcion == 4:
        print("Elejiste la opcion 4-Obtener un promedio de edad de los estudiantes.")
        print("//////////////////////")
        
        promedio_de_edad(estudiantes)
        
        input("ENTER PARA CONTINUAR")
        
    if opcion == 5:
        print("Elejiste la opcion 5-Informar el alumno con mayor promedio de notas. Mostrar nombre y apellido")
        print("//////////////////////")
         
        estudiante_mejor_promedio(estudiantes)
        
        input("ENTER PARA CONTINUAR")
        
    if opcion == 6:
        print("Elejiste la opcion 6-Listar nombre y apellido de los alumnos que forman el grupo “Club de Informática” con sus respectivos promedios")
        print("//////////////////////")
        
        lista_estudiantes_club_de_informatica(estudiantes)
        
        input("ENTER PARA CONTINUAR")
        
    if opcion == 7:
        print("Elejiste la opcion 7-Listar legajo, nombre, apellido y programas que cursan los alumnos más jóvenes.")
        print("//////////////////////")
        
        estudiante_mas_joven(estudiantes)
        
        input("ENTER PARA CONTINUAR")
        
        
    if opcion == 8:
        print("Elejiste la opcion 8-Programa finalizado adios!!")
        break