def mediana(lista):
 
    if (len(lista)%2)!=0:
        a=len(lista)//2
        print("La mediana de la siguiente lista:\n",b,"\nes ",lista[a])
    else:
        a=len(lista)//2
        c=(lista[a]+lista[a+1])/2
        print("La mediana de la siguiente lista es: ",c,".")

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
mediana(b)