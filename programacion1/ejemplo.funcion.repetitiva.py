def primo(numero:int,divisor=2)->bool:
    if numero<2:
        return False
    
    elif divisor >= numero:
        return True
    
    elif numero % divisor == 0:
        return False
    
    else:
        return primo(numero, divisor + 1)
        
numero = int(input("Ingrese un número: "))

if primo(numero):
    print("El número",numero,"es primo")
else:
    print("El número",numero, "no es primo")