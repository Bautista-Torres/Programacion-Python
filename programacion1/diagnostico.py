#Desarrollar un programa en python que:
# 1-Solicite 2 números al usuario

# 2-Realice la suma de los mismos

# 3-Si el resultado es menor a 30 mostrar el mensaje "Es menor"
#   Si el resultado está entre 30 y 50 mostrar el menaje "Es intermedio"
#   Si el resultado está entre 50 y 100 mostrar el mensaje "Es mayor"

numero1 = int(input("Ingrese numero: "))
numero2 = int(input("Ingrese otro numero: "))

suma = numero1 + numero2

if suma>=50 and suma<=100:
    print("Es mayor")
    
elif suma>=30:
    print("Es intermedio")
    
else:
    print("Es menor")