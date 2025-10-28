def sumatoria(a,b):
    c=a+b
    print(f"{a} + {b} = {c}")

while True:
    try:
        d=float(input("Ingrese el primer número: "))
    except:
        print("Introduzca un valor válido.")
    else:
        break
while True:
    try:
        e=float(input("Ingrese el segundo número: "))
    except:
        print("Introduzca un valor válido.")
    else:
        break
sumatoria(d,e)