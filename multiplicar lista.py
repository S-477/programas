def multiplicar_lista(lista,numero):
    a = []
    if lista:
        for i in lista:
            r=i*numero
            a.append(r)
    else:
        print("No hay valores en la lista para multiplicar.")
    print(a)
        
try:
    b=[]
    while True:
        des=input("Desea introducir un número?")
        if des=="Y" or des=="y":
            r=float(input("Introduzca el número: "))
            b.append(r)
        else:
            break
except:
    print("Valor inválido.")

try:
    c=float(input("Introduzca el valor a multiplicar la lista:"))
except:
    print("Valor inválido.")
        
multiplicar_lista(b,c)