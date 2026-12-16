def llegir_llista():

    l = list()
    e = "a"

    while e != "":
        e = input("Introdueix una paraula (Intro per acabar): ")
        if e != "":
            l.append(e)

    return l


def paraula_mes_llarga(l):

    llarga = ""

    for e in l:
        if len(e) > len(llarga):
            llarga = e

    return llarga


# Programa principal
l = llegir_llista()
print("La paraula més llarga és:", paraula_mes_llarga(l))
