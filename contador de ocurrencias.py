def contar_ocurrencias(cadena,palabra):
    cadena = cadena.replace(" ", "").lower()
    palabra = palabra.lower()
    a=cadena.count(palabra)
    print(f"la palabra {palabra} aparece ",a," veces en la cadena.")

b=input("Introduzca una cadena: ")
c=input("Introduce una palabra a buscar en la cadena: ")
contar_ocurrencias(b,c)