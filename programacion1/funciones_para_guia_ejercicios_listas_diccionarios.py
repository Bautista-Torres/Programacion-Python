def linea(numero_espacios:int):
        print("|" + "-"*numero_espacios)

def normalizar_datos(lista_lady_gaga:list):
    
    
    
    print("{0} | {1} | {2} | {3} | {4} | {5}".format(
        "|" +"TITULO".center(41),
        "COLABORADORES".center(30),
        "VISTAS".center(30),
        "DURACION".center(10),
        "lINKS".center(50),
        "FECHA DE LANZAMIENTO   |".center(15)
    ))
    
    for i in range(len(lista_lady_gaga)):
        tema = lista_lady_gaga[i]["Tema"]
        colaboradores = ""
        titulo = ""
        hay_guion = False
        
        for j in range(len(tema)):
            if tema[j] == "-":
                hay_guion = True
                continue
            
            if hay_guion:
                titulo += tema[j]
            else:
                colaboradores += tema[j]
                
        if titulo == "":
            titulo = colaboradores
            colaboradores = "Ninguno"
                
        vistas = lista_lady_gaga[i]["Vistas"]
        duracion = lista_lady_gaga[i]["Duracion"]
        link = lista_lady_gaga[i]["Link Youtube"]
        fecha_de_lanzamiento = lista_lady_gaga[i]["Fecha lanzamiento"]  
            
        
        print("{0} | {1} | {2} | {3} | {4} | {5}".format(
            "|" +titulo.center(41), 
            colaboradores.center(30), 
            vistas.center(30), 
            duracion.center(10), 
            link.center(50),
            fecha_de_lanzamiento.center(15) + "        |", linea(220)
        ))
        

def colaboradores(lista_lady_gaga:list):
            
    lista_colaboradores = []
        
    for i in range(len(lista_lady_gaga)):
        tema = lista_lady_gaga[i]["Tema"]
        colaboradores = ""
        
        for j in range(len(tema)):
            if tema[j] == "-":
                break
            if tema[j] != "|":
                colaboradores += tema[j]
            else:
                lista_colaboradores.append(colaboradores)
                colaboradores = ""
        
        if colaboradores != "" and "-" in tema:
            lista_colaboradores.append(colaboradores)
            
    return lista_colaboradores
        
        
        
        
        
        
def mostrar_lista_de_temas(lista_temas:list):
    
    print("{0} | {1} | {2}".format(
        "Titulo".center(47),
        "Duracion".center(30),
        "Vistas".center(30) +"|"
    ))
    
    for i in range(len(lista_temas)):
        tema = lista_temas[i]["Tema"]
        duracion = lista_temas[i]["Duracion"]
        vistas = lista_temas[i]["Vistas"]
        
        print("{0} | {1} | {2}".format(
            "|"+tema.center(46),
            duracion.center(30),
            vistas.center(30)+ "|",linea(113) 
            
        ))
      
        

def ordenar_temas_duracion(lista_temas:list):
    for i in range(len(lista_temas)-1):
        for j in range(i+1, len(lista_temas)):
            if lista_temas[i]["Duracion"] < lista_temas[j]["Duracion"]:
                aux = lista_temas[i]
                lista_temas[i] = lista_temas[j]
                lista_temas[j] = aux
                
        print(lista_temas[i]["Tema"] + "  Duracion: " +lista_temas[i]["Duracion"] +"'")
        
        
        
def promedio_de_vistas(lista_lady_gaga:list):
    suma = 0
    
    for i in range(len(lista_lady_gaga)):
        vistas = lista_lady_gaga[i]["Vistas"]
        numero = ""
        
        for j in range(len(vistas)):
            if vistas[j] >= "0" and vistas[j] <= "9":
                numero += vistas[j]
                
        suma += int(numero)
        
    promedio = suma / len(lista_lady_gaga)
    print("El promedio de vistas es:",promedio, "Millones")
    

def maxima_reproduccion(lista_lady_gaga:list):
    mayor_cantidad = lista_lady_gaga[0]
    
    for i in range(1,len(lista_lady_gaga)):
        if lista_lady_gaga[i]["Vistas"] > mayor_cantidad["Vistas"]:
            mayor_cantidad = lista_lady_gaga[i]
            
    print("El video mas reproducido tiene:",mayor_cantidad["Vistas"])
    

def minima_reproduccion(lista_lady_gaga:list):
    menor_cantidad = lista_lady_gaga[0]
    
    for i in range(1, len(lista_lady_gaga)):
        if lista_lady_gaga[i]["Vistas"] < menor_cantidad["Vistas"]:
            menor_cantidad = lista_lady_gaga[i]
            
    print("El video menos reproducido tiene:",menor_cantidad["Vistas"])
    
