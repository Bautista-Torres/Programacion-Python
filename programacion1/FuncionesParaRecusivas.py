def sumar_naturales(numero:int)->int:
    if numero <=1:
        return numero
    else:
        return numero + sumar_naturales(numero-1)