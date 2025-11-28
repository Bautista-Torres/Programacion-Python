#1)
def calculador_area(base:int,altura:int)->int:
    area = base * altura
    return area


#2)
def area_circulo(radio:float)->float:
    area = 3.14 * (radio**2)
    return area


#3)
def par_o_impar(numero:int):
    if numero % 2 == 0:
        print("El numero es par")
    else:
        print("El numero es impar")
   
     
#4)   
def par_o_impar2(numero:int)->bool:
    if numero % 2 == 0:
        return True
    else:
        return False


#5)
def numero_maximo(numero:int,numero2:int,numero3:int)->int:
    if (numero > numero2) and (numero >numero3):
        return numero
    elif (numero2 > numero3) and (numero2 > numero):
        return numero2
    else:
        return numero3
   
    
#6)
def potencia(base:int,exponente:int)->int:
    resultado = base ** exponente
    return resultado


#7)
def primo_o_no(numero:int)->bool:
    if numero <2:
        return False
    
    for i in range(2, numero):
        if numero % i == 0:
            return False
    return True


#8)
def cantidad_primo(numero:int)->int:
    contador = 0
    for i in range(2, numero + 1):
        for j in range(2,i):
            if i % j == 0:
                break
        else:
            print(i)
            contador += 1
    return contador


#9)
def multiplicar(numero:int,inicio:int,fin:int):
    for i in range(inicio,fin+1):
        resultado = numero * i
        print(numero,"X",i,"=",resultado)

        
#10)
def entero()->int:
    numero = input("Ingrese numero: ")
    return numero


#11) 
def flotante()->float:
    numero = float(input("Ingrese un numero: "))
    return numero

#12)
def texto(usuario:str)->str:
    return usuario
