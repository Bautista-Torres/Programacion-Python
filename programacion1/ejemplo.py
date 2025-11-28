x = 8
y = -1
z = 5

if x>0:
    if y < 0:
        w = x*2-(-y)
    else:
        w = x + y + z
elif x + y < z:
    if z % 2 == 0:
        w = z* y
    else:
        match z % 3:
            case 0:
                w = z + x
            case 1:
                w= z-y
            case _:
                w = z * (x + y)
else:
    if x == y or y == z:
        w = x - z
    else:
        w = y ** 2 - z
resultado = 100
if w > 10:
    v = w // 2
elif w < 0:
    if x % 2 == 0:
        v = -1 * w
    else:
        v = w + z
else:
    match w % 4:
        case 0:
            v = w + x
        case 1:
            v = w - y
        case _:
            v = w * z
    resultado = v
print(resultado)

