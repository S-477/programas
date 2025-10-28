def palindromo_recognizer(a):
    b= a[::-1]
    if b.lower().replace(" ","") == a.lower().replace(" ",""):
        print(f'"{a}" es un palíndromo')
    else:
        print(f'"{a}" no es un palíndromo :c')
        
palindromo_recognizer(input("Introduzca una cadena de caracteres: "))