b = []
def calcular_media(lista,num_val):
    c = 0
    for i in lista:
        c+=i
    print(f"La media es de: ", c/num_val)
    
while True:
    try:
        a=int(input("Introduzca el número de valores a los que quiera tomar la media: "))
    except:
        print("Introduzca un valor válido.")
    else:
        break
for i in range(a):
    r=float(input(f"Introduce el número {str(i+1)}: "))
    b.append(r)
    
calcular_media(b,a)
