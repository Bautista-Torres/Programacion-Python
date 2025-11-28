#Funcion q llame/invoque/ejecute a ambas funciones
"""def procesar_datos(personas:list, func_operacion:callable):
    return func_operacion(personas)

def obtener_mayores_edad(personas:list)-> list:
    lista_mayores = []
    
    for e_personas in personas:
        if e_personas["edad"] >= 18:
            lista_mayores.append(e_personas)
    
    
    return lista_mayores

def obtener_promedio_edad(personas:list)-> float:
    suma = 0
    for e_persona in personas:
        suma += e_persona["edad"]
    promedio = suma / len(personas)
    return promedio
"""

#Obtener a los mayores de 18 años

"""lista_mayores_obtenidos = procesar_datos(personas, obtener_mayores_edad)

print(lista_mayores_obtenidos)"""

#Calcule el promedio de edad

"""promedio_edad = procesar_datos(personas, obtener_promedio_edad)

print("El promedio es:",promedio_edad)"""

#Utilizar paradigma funcional usando funciones como parametros de otras funciones



#Aplicar filtros
#funcion para procesar un filtro
def procesar_filtro(campo:str, persona:dict, filtro:str):
    retorno = False
    if persona[campo] == filtro:
        retorno = True
    return retorno


def filtrar_lista(funcion:callable, lista_personas:list, campo:str, filtro:str):
    lista_filtrada = []
    
    for e_persona in lista_personas:
        if funcion(campo, e_persona, filtro):
            lista_filtrada.append(e_persona)
            
    return lista_filtrada


personas = [
        {"nombre": "Ana", "edad": 22 , "Sexo": "f"},
        {"nombre": "Luis", "edad": 17, "Sexo": "m"},
        {"nombre": "Carlos", "edad": 35, "Sexo": "m"},
        {"nombre": "Lucia", "edad": 15, "Sexo": "f"},
        {"nombre": "Marta", "edad": 29, "Sexo": "f"}
]

campo = "Sexo"
valor = "m" #filtro

lista_hombres = filtrar_lista(procesar_filtro, personas, campo, valor)

print(lista_hombres)