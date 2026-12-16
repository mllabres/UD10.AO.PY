
def llegir_llista():

    l = list()
    e = "a"

    while e != "":
        e = input("Introdueix un número (Intro per acabar): ")
        if e != "":
            l.append(int(e))

    return l


def crear_punts(l):

    for e in l:
        print("." * e)


# Programa principal
l = llegir_llista()
crear_punts(l)