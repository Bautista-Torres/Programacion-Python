nombre_usuario = input("Ingrese su nombre y apellido: ")
usuario_nota1 = float(input("Ingrese su primera nota del 1 al 10: "))
usuario_nota2 = float(input("Ingrese su segunda nota del 1 al 10: "))
usuario_nota3 = float(input("Ingrese su tercera nota del 1 al 10: "))

print(nombre_usuario)

promedio = (usuario_nota1+usuario_nota2+usuario_nota3)/3
print(promedio)

if promedio<4:
    print("Su estado academico es Recupera")
elif promedio<=5:
    print("Su estado academico es Regulariza")
else:
    print("Su estado academico es Promociona")

porcentaje = (usuario_nota1/10)*100
porcentaje2 = (usuario_nota2/10)*100
porcentaje3 = (usuario_nota3/10)*100

if (usuario_nota1==usuario_nota2) and (usuario_nota2==usuario_nota3):
     print("Rendimiento uniforme") 
    

