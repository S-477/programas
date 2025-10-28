def contar_vocales(b):
    num_vocales = 0
    for i in a:
        if i in "aeiouáéíóúÁÉÍÓÚAEIOU":
            num_vocales +=1
    print(f"En '{a}' hay {str(num_vocales)} vocales.")
while True:
    try:
        a = input("Introduzca una cadena: ")
    except:
        print("Introduzca una cadena válida.")
    else:
        break
contar_vocales(a)