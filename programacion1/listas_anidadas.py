from programacion1.funciones_para_listas_anidadas import *

# LISTAS ANIDADAS
# Ejercicio 1: El almacén de barrio nos pide un programa para almacenar, ordenar y
# controlar stock de su mercadería por día.
# Comienza el día con la siguiente disposición en su góndola:
# Cada celda (fila/columna) muestra la ubicación de cada producto, ejemplo: en (1,2)
# se guardan las botellas, etc.
# Armar la lista de Productos con nombre, cantidad y ubicación (fila, columna)

productos = [
    ["botellas", 3, [1,2]],
    ["frascos", 8, [1,4]],
    ["fideos", 4, [2,3]],
    ["leche", 6, [3,4]]
]

for i in range(len(productos)):
    print(productos[i])
    
    
    
# Ejercicio2)Armar menu de opciones


    
def menu():
    
    
    
    while True:
        
        print("Opcion 1) Alta de producto")
        print("Opcion 2) Baja de producto")
        print("Opcion 3) Modificar producto")
        print("Opcion 4) Listar de producto")
        print("Opcion 5) Lista de producto ordenados por nombre")
        print("Opcion 6) Salir")
        
        opcion = int(input("Elije una opcion: "))
        opcion = validacion(opcion)
            
        if opcion == 1:
            print("Estas en la opcion 1")
            
            ocupado = False
            
            nombre = input("Ingres nombre del nuevo producto: ")
            cantidad = int(input("Ingrese la cantidad: "))
            fila = int(input("Ingrese la fila: "))
            columna = int(input("Ingrese la columna: "))
            
            '''for i in range(len(productos)):
                if'''

        
            productos.append([nombre,cantidad,[fila,columna]])
            
            for i in range(len(productos)):
                print(productos[i])
            
            input("Presione ENTER para volver al menu ")
        
        elif opcion == 2:
            print("Estas en la opcion 2")
            input("Presione ENTER para volver al menu ")
            
        elif opcion == 3:
            print("Estas en la opcion para cambiar ubicacion de producto")
            nombre = input("Ingrese nombre del producto que desea modificar: ")
            for i in range(len(productos)):
                if productos[i] == nombre:
                    print("Producto encontrado")
                    nueva_ubicacion = int(input("Ingrese numero de su nueva ubicacion: "))
                    
            
            input("Presione ENTER para volver al menu ")
            
        elif opcion == 4:
            print("Lista de productos: ")
            
            mostrar_lista(productos)
            
            input("Presione ENTER para volver al menu ")
            
        elif opcion == 5:
            print("Lista ordenada por nombre: ")
            lista_ordenada(productos)
            
            mostrar_lista(productos)
                
            input("Presione ENTER para volver al menu ")
            
        elif opcion == 6:
            print("Estas en la opcion 6 Adios!")
            break
        
menu()
    
    
    