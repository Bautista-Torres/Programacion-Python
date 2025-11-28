# UTN Technologies, una reconocida software factory se encuentra en la búsqueda
# de ideas para su próximo desarrollo en Python, que promete revolucionar el
# mercado.
# Las posibles aplicaciones son las siguientes:
# ● Inteligencia artificial (IA),
# ● Realidad virtual/aumentada (RV/RA),
# ● Internet de las cosas (IOT)
# Para ello, la empresa realiza entre sus empleados una encuesta, con el
# propósito de conocer ciertas métricas.
# A) Los datos a ingresar por cada empleado encuestado son:
# ● nombre del empleado
# ● edad (no menor a 18)
# ● género (Masculino - Femenino - Otro)
# ● tecnologia (IA, RV/RA, IOT)
# B) Cargar por terminal 10 encuestas.
# C) Determinar:
# 1. Cantidad de empleados de género masculino que votaron por IOT o IA,
# cuya edad esté entre 25 y 50 años inclusive.
# 2. Porcentaje de empleados que no votaron por IA, siempre y cuando su
# género no sea Femenino o su edad se encuentre entre los 33 y 40.
# 3. Nombre y tecnología que votó, de los empleados de género masculino con
# mayor edad de ese género.

primerPunto = 0
segundoPunto = 0
cantidad = 0
edad = 0
empleadoMayorEdad = 18
nombreMayor = ""
tecnologiaMayor = ""
porcentajeSegundoPunto = 0

while cantidad < 3:
    nombreDeEmpleado = input("Ingrese su nombre: ")
    edad = int(input("Ingrese su edad: "))
    
    while edad <18:
        edad = int(input("Error: Tiene que ser mayor de edad: "))
    
    if cantidad == 0:
        empleadoMayor = edad
    else:
        if edad > empleadoMayor:
            empleadoMayor = edad
    
    genero = input("Ingrese su genero (masculino, femenino u otros): ")
    while genero != "masculino" and genero != "femenino" and genero != "otros":
        genero = input("Error: Ingrese su genero nuevamente: ")
    
    tecnologia = input("Ingrese su tecnologia (IA, RV/RA, IOT): ")
    while tecnologia != "IA" and tecnologia != "RV" and tecnologia != "RA" and tecnologia != "IOT":
        tecnologia = input("Error: Ingrese tecnologia correcta")
    
    if genero == "masculino" and (edad >= 25 and edad <=50) and (tecnologia == "IOT" or tecnologia == "IA"):
        primerPunto += 1
    
    if tecnologia != "IA" and (genero != "femenino" or (edad >=33 and edad <=40)):
        porcentajeSegundoPunto+=1
    
    if genero == "masculino":
        if edad > empleadoMayorEdad:
            empleadoMayorEdad = edad
            nombreMayor = nombreDeEmpleado
            tecnologiaMayor = tecnologia
        
    cantidad +=1
       
segundoPunto = (porcentajeSegundoPunto * 100) / cantidad


print("La cantidad es",primerPunto)
print("La porcentaje es",segundoPunto,"%")
print("Los nombres son",nombreMayor,"y voto/votaron a",tecnologia)