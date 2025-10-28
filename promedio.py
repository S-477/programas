def promedio(lista):
    a=0
    num=0
    for i in lista:
        a+=i
        num+=1
    if num!=0:
        promedio = a/num
        print("El promedio es de: ",promedio)
    else:
        print("No hay valores.")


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

        
promedio(b)
