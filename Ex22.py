def superposicio(llista1, llista2):


    for element in llista1:
        if element in llista2:
            return True

    return False


# Programa principal
llista1 = input("Introdueix els elements de la primera llista separats per comes: ").split(",")
llista2 = input("Introdueix els elements de la segona llista separats per comes: ").split(",")

if superposicio(llista1, llista2):
    print("Les dues llistes tenen elements en comú.")
else:
    print("Les dues llistes no tenen cap element en comú.")