def gran_de_tres(x, y, z):
    if x >= y and x >= z:
        return x
    elif y >= x and y >= z:
        return y
    else:
        return z


# Programa principal
a = int(input("Introdueix el primer número: "))
b = int(input("Introdueix el segon número: "))
c = int(input("Introdueix el tercer número: "))

print("El major dels tres números {} , {} i {} és {}".format(a, b, c, gran_de_tres(a, b, c)))