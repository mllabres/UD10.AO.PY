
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


def imatge():

    print("Introdueix els números de la primera part de la imatge:")
    l = llegir_llista()

    print("Introdueix els números de la segona part de la imatge:")
    l2 = llegir_llista()

    crear_punts(l)
    crear_punts(l2)


# Programa principal
imatge()