def mayor_de_varios_numeros(lista):
    if lista:
        a=lista[0]
        for i in lista:
            if i>a:
                a=i
        print(a)
    else:
        print("No hay valores en la lista.")
try:
    b = []
    while True:
        des=input("Desea introducir un número?(Y/N): ")
        if des == "Y" or des=="y":
            r=float(input("Introduzca el número: "))
            b.append(r)
        else:
             break
except:
    print("Introduzca un valor válido.")
    
mayor_de_varios_numeros(b)