def num_mayor(num1,num2,num3):
    if num1 > num2:
        if num1 > num3:
            a=num1
        else:
            a=num3
    elif num2 > num3:
        a=num2
    else:
        a=num3
    print("El número mayor es: ", a)
    
b=int(input("Introduzca el número 1 (solo enteros): "))
c=int(input("Introduzca el número 2: "))
d=int(input("Introduzca el número 3: "))
num_mayor(b,c,d)