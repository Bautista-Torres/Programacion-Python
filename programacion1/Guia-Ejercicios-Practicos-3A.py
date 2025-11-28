##1)Escribir un programa que muestre por pantalla "bienvenidos a la utn"

##print("bienvenidos a la utn")

##2)Escribir un programa que pregunte el nombre del usuario en la consola(usando input) y después de que el usuario lo introduzca muestre por pantalla la cadena ”<nombre>”, 
# donde <nombre> es el nombre que el usuario haya introducido.

##nombre = input("Introdusca su nombre ")
##input(nombre)

##3)Se deberá obtener tanto el nombre como la edad usando input y luego mostrar los datos concatenados con print.

##nombre = input("Ingrese su nombre ")
##edad = int(input("Ingrese su edad "))

##print("Usted se llama",nombre,"y su edad es",edad,"años")

##4)Tenemos que obtener los valores (por input) que el usuario nos ingrese (operador_a y operador_b), transformarlos en números enteros, realizar la operación suma y luego mostrar 
#el resultado de la misma utilizando print.

##operador_a = int(input("Ingrese un valor "))
##operador_b = int(input("Ingrese otro valor "))

##suma = (operador_a + operador_b)

##print("El resultado de la suma es: ",suma)

##5)Se deberá crear un programa que muestre cada operación (suma, resta, multiplicación, y división), tenemos que obtener los valores (por input) que el usuario nos ingrese (operador_a y operador_b), 
# transformarlos en números enteros, realizar dicha operación y luego mostrar el resultado de la misma utilizando print.

##operador_a = int(input("Ingrese un valor: "))
##operador_b = int(input("Ingrese otro valor: "))

##suma = (operador_a + operador_b)
##resta = (operador_a - operador_b)
##division = (operador_a / operador_b)
##multiplicacion = (operador_a * operador_b)

##print("El resultado de la suma es:",suma)
##print("El resultado de la resta es:",resta)
##print("El resultado de la division es:",division)
##print("El resultado de la multiplicacion es:",multiplicacion)

##6)Tenemos que obtener los valores (por input) que el usuario nos ingrese (operador_a y operador_b), transformarlos en números enteros, realizar la operación que nos permita 
# obtener el resto de una división y luego mostrar el resultado de la misma utilizando print.

##operador_a = int(input("Ingrese un valor: "))
##operador_b = int(input("Ingrese otro valor: "))
##restoDivision = (operador_a % operador_b)

##print("El resto de dividor",operador_a,"por",operador_b,"es",restoDivision)

##7)Tenemos que obtener el sueldo (por input) que el usuario nos ingrese , transformarlo en número entero y mostrar el importe de sueldo actualizado con el incremento del 15%
# utilizando print.

##sueldo = int(input("Ingrese su sueldo "))
##porcentajeSueldo = (sueldo*15)/100
##sueldo_con_aumento = porcentajeSueldo + sueldo

##print(sueldo_con_aumento)

##8)Tenemos que obtener los valores (por input) que el usuario nos ingrese (sueldo e incremento), transformarlos en números enteros y mostrar el importe de sueldo actualizado con el
#incremento porcentual utilizando print.

##sueldo = int(input("Ingrese su sueldo "))
##incremento = int(input("Ingrese su incremento "))

##sueldoFinal = sueldo + ((incremento*sueldo)/100)

##print(sueldoFinal)

##9)Tenemos que crear un programa que deberá obtener el importe que ingrese el usuario por consola(input), transformar en número y mostrar el importe actualizado con un descuento
##del 20% utilizando print

##importe = int(input("Ingrese su importe "))
##porcentaje = (importe*20)/100
##importe_con_descuento = (importe - porcentaje)

##print(importe_con_descuento)

##10)Tenemos que crear un programa que deberán obtener el importe y el descuento que ingrese el usuario por consola, transformarlos en números y mostrar el importe actualizado con el
#descuento utilizando print.

##importe = int(input("Ingrese su importe "))
##porcentaje = int(input("Ingrese el porcentaje "))

##descuento = (importe*porcentaje)/100
##importe_descuento = (importe - descuento)

##print(importe_descuento)


                                                                        ##EJERCICIOS INTEGRADORES

##Agencia de viaje:
##Para saber el costo de un viaje necesitamos el siguiente algoritmo, sabiendo que el precio por kilo de pasajero es 1000 pesos.Se ingresan todos los datos por PROMPT los datos a solicitar
#de dos personas son: nombre, edad y peso 

##Se pide armar el siguiente mensaje:
#"Hola jose y maria , sus pesos son 80 kilos y 60 kilos respectivamente, sumados da 140 kilos, el promedio de edad es 33 y su viaje vale 140000 pesos "

##nombre = input("Ingrese su nombre ")
##nombre2 = input("Ingrese su nombre ")
##edad = int(input("Ingrese su edad "))
##edad2 = int(input("Ingrese su edad "))
##promedio_edad = (edad+edad2)/2
##peso_nombre = int(input("Ingrese su peso "))
##peso_nombre2 = int(input("Ingrese su peso "))
##suma_peso = (peso_nombre + peso_nombre2)
##precio_kilo_pasajero = (suma_peso * 1000)

##print("Hola",nombre,"y",nombre2,"sus pesos son de",peso_nombre,"kilos y",peso_nombre2,"kilos respectivamente, sumados da",suma_peso,"kilos, el promedio de edad es",promedio_edad,"y su viaje vale",precio_kilo_pasajero,"pesos")



##Empresa de camiones:

## Para el departamento de logística:
##A. Es necesario saber la cantidad de camiones que harían falta para transportar los materiales que se utilizarán para la construcción de un edificio. Para ello, se ingresa la 
# cantidad de toneladas necesarias de materiales a transportar. El programa deberá informar la cantidad de camiones, sabiendo que cada uno de ellos puede transportar por viaje 3500kg.

##B. A partir del ingreso de la cantidad de kilómetros que tiene que recorrer estos camiones para llegar al destino de la obra, necesitamos que el programa informe cual es el tiempo
# (en horas) que tardará cada uno de los camiones, si sabemos que cada camión puede ir a una velocidad máxima y constante de 90 km/h.
