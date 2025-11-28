def validacion(numero:int)->int: #PARA VALIDAR LA OPCION
    while (numero < 1) or (numero > 8):
        numero = int(input("ERROR: ingrese numero del 1 al 8: "))
    return numero

def mostrar_menu(menu:list): #PARA MOSTRAR EL MENU
    print("1-Listar los alumnos por orden ascendente de apellido, si se repite, ordenar por nombre. Mostrar legajo, nombre, apellido y edad")
    print("2-Obtener el promedio de notas para cada estudiante")
    print("3-Listar legajo, nombre, apellido y edad de los estudiantes que cursan el programa de “Ingenieria en Informatica")
    print("4-Obtener un promedio de edad de los estudiantes.")
    print("5-Informar el alumno con mayor pomedio de notas. Mostrar nombre y apellido")
    print("6-Listar nombre y apellido de los alumnos que forman el grupo “Club de Informática” con sus respectivos promedios")
    print("7-Listar legajo, nombre, apellido y programas que cursan los alumnos más jóvenes.")
    print("8-Salir del programa")

def lista_alumno_ordenada_ascendente(lista_estudiantes:list): #PARA PUNTO 1)
    for i in range(len(lista_estudiantes)-1):
                for j in range(i+1,len(lista_estudiantes)):
                    if(lista_estudiantes[i]["apellido"] > lista_estudiantes[j]["apellido"]):
                        
                        aux = lista_estudiantes[i]
                        lista_estudiantes[i] = lista_estudiantes[j]
                        lista_estudiantes[j] = aux
                        
                    elif lista_estudiantes[i]["apellido"] == lista_estudiantes[j]["apellido"]:
                        if lista_estudiantes[i]["nombre"] > lista_estudiantes[j]["nombre"]:
                            aux = lista_estudiantes[i]
                            lista_estudiantes[i] = lista_estudiantes[j]
                            lista_estudiantes[j] = aux
                    
                    
                    
def mostrar_estudiantes(lista_estudiantes:list): #PARA EL PUNTO 1) MOSTRAR FORMATO COLUMNADO EN TODOS
    for i in range(len(lista_estudiantes)):
            print("LEGAJO:",lista_estudiantes[i]["legajo"])
            print("NOMBRE:",lista_estudiantes[i]["nombre"])
            print("APELLIDO:",lista_estudiantes[i]["apellido"])
            print("EDAD:",lista_estudiantes[i]["edad"])
            print("///////")
            
            
                        
def calcular_promedio_notas(lista_notas:list): #PARA PUNTO 2)
    
    lista_promedio_notas = []
    
    for i in range(len(lista_notas)):
            suma_total_notas = 0
            for j in range(len(lista_notas[i]["notas"])):
                suma_total_notas += lista_notas[i]["notas"][j]
            promedio = suma_total_notas / len(lista_notas[i]["notas"])
            
            lista_promedio_notas.append(promedio)
            
    return lista_promedio_notas
        


          
def mostrar_estudiantes(lista_estudiante, lista_promedio_notas):
    for i in range(len(lista_estudiante)):
        print(lista_estudiante[i]["nombre"])
        print(lista_promedio_notas[i])

    
       
            
def lista_estudiantes_ingenieria_en_informatica(lista_estudiantes): #PARA PUNTO 3)
    for i in range(len(lista_estudiantes)):
            if lista_estudiantes[i]["programa"]["nombre"] == "Ingenieria en Informatica":
                mostrar_estudiantes([lista_estudiantes[i]])            
                 


def promedio_de_edad(lista_estudiante:list): #PARA PUNTO 4)
    suma_total_edad = 0
        
    for i in range(len(lista_estudiante)):
        suma_total_edad += lista_estudiante[i]["edad"]
        
    promedio_edad = suma_total_edad / len(lista_estudiante)
        
    print("El promedio de edad es:",promedio_edad,"años")
    print("///////") 
        


def promedio_individual_de_notas(lista_notas):
    suma = 0
    for i in range(len(lista_notas["notas"])):
        suma += lista_notas["notas"][i]
    promedio = suma / len(lista_notas["notas"])
    return promedio
    
       
       
def estudiante_mejor_promedio(lista_notas): #PARA PUNTO 5)
    mayor_promedio = promedio_individual_de_notas(lista_notas[0]) 
        
    estudiantes_mayor_promedio = ["El estudiante " + lista_notas[0]["nombre"] + " " + lista_notas[0]["apellido"]]
        
    for i in range(1, len(lista_notas)):
        promedio = promedio_individual_de_notas(lista_notas[i])
        if promedio > mayor_promedio:
            mayor_promedio = promedio
                
            estudiantes_mayor_promedio = ["El estudiante " + lista_notas[i]["nombre"] + " " + lista_notas[i]["apellido"]]
                
        elif promedio == mayor_promedio:
                
            estudiantes_mayor_promedio.append("El estudiante "+ lista_notas[i]["nombre"]+ " " + lista_notas[i]["apellido"])
                
    print("Estudiante/s con mayor promedio de", mayor_promedio, ":")
    for i in range(len(estudiantes_mayor_promedio)):
        print(estudiantes_mayor_promedio[i]) 
        
             
        
def mostrar_nombre_apellido(lista_estudiantes): #PARA PUNTO 6)
    print("NOMBRE:",lista_estudiantes["nombre"])
    print("APELLIDO:",lista_estudiantes["apellido"])
    print("PROMEDIO:", promedio_individual_de_notas(lista_estudiantes))
    print("///////")
  
    

def lista_estudiantes_club_de_informatica(lista_estudiantes): #PARA PUNTO 6)
    pertenece = False #bandera para saber si alguno pertence
    
    for i in range(len(lista_estudiantes)):
            if ("grupos" in lista_estudiantes[i]) and (len(lista_estudiantes[i]["grupos"]) > 0):
                if (lista_estudiantes[i]["grupos"][0]["nombre"] == "Club de Informatica") or (len(lista_estudiantes[i]["grupos"]) > 1 and lista_estudiantes[i]["grupos"][1]["nombre"] == "Club de Informatica"):
                    mostrar_nombre_apellido(lista_estudiantes[i])
                    pertenece = True #marco que al menos uno pertenece
                    
    if not pertenece:
        print("Ningún estudiante pertenece al Club de Informática.")
        


def estudiante_mas_joven(lista_estudiantes): #PARA PUNTO 7)
    menor_edad = lista_estudiantes[0]["edad"]
        
    estudiante_misma_edad = [lista_estudiantes[0]["nombre"] + " " + lista_estudiantes[0]["apellido"] + " LEGAJO: "+ str(lista_estudiantes[0]["legajo"])]
        
    for i in range(1, len(lista_estudiantes)):
        edad_siguiente = lista_estudiantes[i]["edad"]
        if edad_siguiente < menor_edad:
            menor_edad = edad_siguiente
            estudiante_misma_edad = [lista_estudiantes[i]["nombre"] + " " + lista_estudiantes[i]["apellido"] + " LEGAJO: "+ str(lista_estudiantes[i]["legajo"])]

        elif edad_siguiente == menor_edad:
            estudiante_misma_edad.append(lista_estudiantes[i]["nombre"]+ " " + lista_estudiantes[i]["apellido"] + " LEGAJO: "+ str(lista_estudiantes[i]["legajo"]))
                
    print("Estudiante/s de menor edad: ")
    for i in range(len(estudiante_misma_edad)):
        print(estudiante_misma_edad[i])