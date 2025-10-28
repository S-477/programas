def area_cilindro(radio,altura):
    area=(2*3.14159*radio*altura)+(2*3.14159*(radio**2))
    print("El area del cilindro sera de ",area,"cm^2")
    
while True:
    try:
        a=float(input("Introduzca el radio: "))
    except:
        print("Introduzca un valor válido")
    else:
        if a<=0:
            print("Introduzca solo valores mayores a 0")
        else:
            break
while True:
    try:
        b=float(input("Introduzca la altura: "))
    except:
        print("Introduzca un valor válido")
    else:
        if b<=0:
            print("Introduzca solo valores mayores a 0: ")
        else:
            break
area_cilindro(a,b)
