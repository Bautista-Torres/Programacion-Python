##Ferrete Lámparas


##En una ferretería se quiere implementar un sistema que permita a los usuarios saber cuánto deberán pagar por la compra de lámparas de bajo consumo. Se tiene en cuenta que todas las lámparas cuestan $800.

##A partir de la cantidad y marca de las lámparas compradas (solo se puede comprar una marca por vez) se aplicará el siguiente descuento:

##Si compra 6 o más  lámparas bajo consumo tiene un descuento del 50%. 

##Si compra 5  lámparas bajo consumo marca "ArgentinaLuz" se hace un descuento del 40 % y si es de otra marca el descuento es del 30%.

##Si compra 4  lámparas bajo consumo marca "ArgentinaLuz" o “FelipeLamparas” se hace un descuento del 25 % y si es de otra marca el descuento es del 20%.

##Si compra 3  lámparas bajo consumo marca "ArgentinaLuz"  el descuento es del 15%, si es  “FelipeLamparas” se hace un descuento del 10 % y si es de otra marca un 5%.

##Por otro lado, si el importe final con descuento suma más de $4000  se obtiene un descuento adicional de 5%.

##Mostrar por pantalla: 

##Marca, cantidad de lámparas, total a pagar sin descuento, el descuento obtenido si corresponde, el descuento adicional (si corresponde) y el total a pagar con descuento.

lampara = 800
marca1 = "ArgentinaLuz"
marca2 = "FelipeLamparas"
compro_lamparas = int(input("Ingrese la cantidad de lamparas que quiera comprar "))
marca = input("Ingrese marca ")

if (compro_lamparas==3 and marca1== marca):
    nueva_lampara = lampara * (15/100)
    precio_descuento_marca1 = lampara-nueva_lampara
    precio_final = precio_descuento_marca1 * compro_lamparas
    print(precio_descuento_marca1)
elif (compro_lamparas == 3 and marca2==marca):
    nueva_lampara = lampara * (10/100)
    precio_descuento_marca2 = lampara- nueva_lampara
    precio_final = precio_descuento_marca2 * compro_lamparas
    print(precio_descuento_marca2)
elif (compro_lamparas==3):
    nueva_lampara = lampara * (5/100)
    precio_descuento_marca3 = lampara-nueva_lampara
    precio_final = precio_descuento_marca3 * compro_lamparas
    print(precio_descuento_marca3)
    

elif (compro_lamparas==4 and (marca1==marca or marca2==marca)):
    nueva_lampara = lampara * (25/100)
    precio_descuento = lampara - nueva_lampara
    precio_final = precio_descuento * compro_lamparas
    print(precio_descuento)
elif (compro_lamparas==4):
    nueva_lampara = lampara * (20/100)
    precio_descuento = lampara - nueva_lampara
    precio_final = precio_descuento * compro_lamparas
    print(precio_descuento)


elif (compro_lamparas==5 and marca1==marca):
    nueva_lampara = lampara * (40/100)
    precio_descuento = lampara - nueva_lampara
    precio_final = precio_descuento * compro_lamparas
    print(precio_descuento)
elif (compro_lamparas==5 and marca2 == marca):
    nueva_lampara = lampara * (30/100)
    precio_descuento = lampara - nueva_lampara
    precio_final = precio_descuento * compro_lamparas
    print(precio_descuento)
elif (compro_lamparas==5):
    nueva_lampara = lampara * (30/100)
    precio_descuento = lampara - nueva_lampara
    precio_final = precio_descuento * compro_lamparas
    print(precio_descuento)
    
    
elif (compro_lamparas>=6):
    nueva_lampara = lampara * (50/100)
    precio_descuento = lampara - nueva_lampara
    precio_final = precio_descuento * compro_lamparas
    print("El descuento es de",precio_descuento,"y el total a pagar es de",precio_final)
    
elif (importe_final>=4000):
    precio_descuento = importe_final * (5/100)
    precio_final = precio_descuento - importe_fina