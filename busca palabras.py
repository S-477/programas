def busca_palabras(cadena,palabra):
    if palabra in cadena:
        print(f"La palabra '{palabra}' sí se encuentra en la cadena '{cadena}'.")
    else:
        print("'{palabra}' no se encuentra dentro de la cadena '{cadena}.'")
a=input("Introduzca una cadena: ")
b=input("Introduzca una palabra a buscar en la cadena anterior: ")
busca_palabras(a,b)