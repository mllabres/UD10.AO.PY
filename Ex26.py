def gran_llista(l):

    gran = l[0]

    for e in l:
        if e > gran:
            gran = e

    return gran


# Programa principal
l = list()
e = "a"

while e != "":
    e = input("Introdueix un número (Intro per acabar): ")
    if e != "":
        l.append(int(e))

print("El número més gran és:", gran_llista(l))