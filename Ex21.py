def invertir(a):
    return a[::-1]


def palindrom(a):

    if a == a[::-1]:
        return True
    else:
        return False


# Programa principal
c = input("Introdueix una paraula: ")
print("La cadena invertida és:", invertir(c))

d = input("Introdueix una altra paraula: ")

if palindrom(d):
    print("La paraula {} és palíndrom!".format(d))
else:
    print("La paraula {} no és palíndrom!".format(d))