def sumar_llista(llista):
    suma = 0
    for numero in llista:
        suma += numero
    return suma


def multiplicar_llista(llista):
    multiplicacio = 1
    for numero in llista:
        multiplicacio *= numero
    return multiplicacio



llista = input("Introdueix els nombres separats per comes: ")

llista = [int(numero) for numero in llista.split(",")]

print("La suma de la llista és:", sumar_llista(llista))
print("La multiplicació de la llista és:", multiplicar_llista(llista))