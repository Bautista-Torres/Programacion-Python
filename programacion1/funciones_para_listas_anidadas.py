def validacion(numero:int)->int:
    while (numero < 1) or (numero > 6):
            numero = int(input("ERROR: opcion invalida. Vuelva a ingresar opcion: "))
    return numero

def lista_ordenada(lista_producto:list):
    for i in range(len(lista_producto)-1):
                for j in range(i+1,len(lista_producto)):
                    if(lista_producto[i] > lista_producto[j]):
                        
                        aux = lista_producto[i]
                        lista_producto[i] = lista_producto[j]
                        lista_producto[j] = aux
                        
def mostrar_lista(lista_producto:list):
    for i in range(len(lista_producto)):
        print(lista_producto[i])