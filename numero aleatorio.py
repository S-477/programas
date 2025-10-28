import random
import webbrowser
url = "https://www.youtube.com/watch?v=gTFoHCyXTIY"
def num_aleatorio():
    b=random.randint(1,100)
    while True:
        try:
            a=int(input("introduce un número entero!!: "))
        except:
            print("Introduce un número válido.")
        else:
            if a==b:
                print("Adivinaste!!")
                webbrowser.open(url)
                break
            elif a>b:
                print("El número adivinado es mayor que el número a adivinar")
            else:
                print("El valor es menor que el  número a adivinar")
num_aleatorio()