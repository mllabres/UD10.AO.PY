def es_vocal(caracter):
    if caracter.lower() in "aeiou":
        return True
    else:
        return False


caracter = input("Introdueix un caràcter: ")

if es_vocal(caracter):
    print("És una vocal")
else:
    print("No és una vocal")