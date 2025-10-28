def calcular_potencia(base,exponente):
    
    if  base and exponente != 0:
        print(f"{str(base)}^{str(exponente)} = ", base**exponente )
    else:
        print("Valor indefinido.")
        
        
while True:
    try:
        a=float(input("Ingrese el valor de la base: "))
    except:
        print("Valor no válido.")
    else:
        break
while True:
    try:
        b=float(input("Ingrese el valor del exponente: "))
    except:
        print("Valor no válido.")
    else:
        break
calcular_potencia(a,b)
