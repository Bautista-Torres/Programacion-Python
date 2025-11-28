#1)
def ordenar_ascendente_nombres(lista_nombre:list, lista_edades:list):
    for i in range(len(lista_nombre)-1):
        for j in range(i+1,len(lista_nombre)):
            if(lista_nombre[i] > lista_nombre[j]):
                #swapeo los nombres de forma ascendente
                aux = lista_nombre[i]
                lista_nombre[i] = lista_nombre[j]
                lista_nombre[j] = aux
                
                #swapeo las edades
                aux2 = lista_edades[i]
                lista_edades[i] = lista_edades[j]
                lista_edades[j] = aux2
                            

#2)
def ascendente_nombres2(lista_nombre:list, lista_puntos:list):
    for i in range(len(lista_nombre)-1):
        for j in range(i+1, len(lista_nombre)):
            if (lista_nombre[i] > lista_nombre[j]) or (lista_nombre[i] == lista_nombre[j] and lista_puntos[i] < lista_puntos[j]):
                #swapear los nombres de manera ascendente
                aux = lista_nombre[i]
                lista_nombre[i] = lista_nombre[j]
                lista_nombre[j] = aux
                
                #swapear los puntos de manera descendente
                aux2 = lista_puntos[i]
                lista_puntos[i] = lista_puntos[j]
                lista_puntos[j] = aux2

#3)
