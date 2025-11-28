'''
ord(letra) obtiene el valor ASCII de la letra.
chr(valor) convierte un valor ASCII en carácter.
Restar 32 al valor ASCII de una letra minúscula la convierte en su equivalente mayúscula.

print("Valor ASCII de una letra: ", ord("p"))

print("Numero ASCII 112 representa el caracter: ", chr(112))'''

# 1)Hacer una funcion q me retorne true o false si una palabra tiene n caracteres.
# (n se pasa por parametro junto a la palabra)



'''def validar_cantidad_caracteres(palabras:str, n:int)->bool:
    longitud = len(palabras)
    if longitud == n:
        return True
    else:
        return False
    
print(validar_cantidad_caracteres("hola",4))
print(validar_cantidad_caracteres("holas", 5))
'''


# 2-Hacer una funcion en python que convierta una palabra en minuscula/mayuscula dependiendo 
# de un parametro "M" o "m".

'''def convertir_palabra(palabra:str, string:str)->str:
    resultado = ""
    
    if palabra == "m":
        for letra in string:
            if ord(letra) >= 65 and ord(letra) <= 90:
                resultado += (chr(ord(letra) + 32))
            else:
                resultado += (letra)
                
    else:
        for letra in string:
            if ord(letra) >= 97 and ord(letra) <= 122:
                resultado += (chr(ord(letra) - 32))
            else:
                resultado += (letra)
                
    return resultado
    
print(convertir_palabra("M", "kilo"))'''

# 3-Hacer una funcion en python retorne TRUE o FALSE si una palabra que le paso por parametro 
# tiene algun digito entre sus caracteres.

def tiene_digito(palabra:str)->bool:
    digitos = "0123456789"
    
    for i in palabra:
        if i in digitos:
            return True
    return False

print(tiene_digito("hola"))   # False
print(tiene_digito("h0la"))   # TRUE