'''
num1 = int(input("Ingrese un numero: "))
num2 = int(input("Ingrese otro numero: "))

def resultado():
    #Printea el resultado de la suma
    print("El resultado es",num1 + num2)
    
resultado()
'''

'''
num1 = int(input("Ingrese numero: "))
num2 = int(input("Ingrese otro numero: "))

def resultado():
    resultado = num1 + num2
    return resultado

print("El resultado es",resultado())
'''

'''
num1 = int(input("Ingrese numero: "))
num2 = int(input("Ingrese otro numero: "))

def resultado(num1:int, num2:int) -> int:
    suma = num1 + num2
    print("El resultado es",suma)

resultado(num1, num2)
'''

num1 = int(input("Ingrese numero: "))
num2 = int(input("Ingrese otro numero: "))

def resultado(num1:int, num2:int)->int:
    suma = num1 + num2
    return suma

print("El resultado es:",resultado(num1,num2))