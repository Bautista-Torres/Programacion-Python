duracion = int(input("Ingrese duracion del viaje en dias: "))
destino = input("Ingrese el destino (nacion o internacional): ")

precio_base = 10000
carga_adicional = 0
descuento = 0

if duracion > 10:
    descuento = 0.15

elif duracion >= 5: 
    if destino == "nacional":
        descuento = 0.05
    else:
        descuento = 0.10
        
if destino == "internacional":
    carga_adicional = 50
        
descuento_total = precio_base * descuento
precio_final = precio_base - descuento_total + carga_adicional

print(f"Precio final del paquete: ${precio_final}")