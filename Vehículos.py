class Vehiculo():
    def __init__(self,marca,combustible=100,velocidad=0):
        self.marca = marca
        self.combustible = combustible
        self.velocidad = velocidad
        
    def acelerar(self):
        self.velocidad+=10
        self.combustible-=5
        if self.combustible<0:
            self.combustible=0
            print("Se ha quedado sin gasolina, después de un tiempo el vehículo se detuvo")
            self.velocidad=0
        print(f"Velocidad: {str(self.velocidad)} Combustible: {str(self.combustible)}")
        
    def frenar(self):
        self.velocidad-=10
        if self.velocidad<=0:
            self.velocidad=0
        print(f"Velocidad: {str(self.velocidad)} Combustible: {str(self.combustible)}")
        
    def recargar(self):
        self.combustible = 100
        self.velocidad = 0
        print("Se ha recargado el vehículo!!")
        
    def get_marca(self):
        return self.marca
    
    def get_combustible(self):
        return self.combustible
    
    def get_velocidad(self):
        return self.velocidad
    
    def set_combustible(self,nuevo_combustible):
        self.combustible=nuevo_combustible
        
    def set_velocidad(self,nueva_vel):
        self.velocidad=nueva_vel
        
    def __str__(self):
        return f"Marca:{self.marca} Velocidad: {str(self.velocidad)}km/h Und. de gasolina: {str(self.combustible)}"

class Carro(Vehiculo):
    def __init__(self,marca):
        super().__init__(marca)
    def acelerar(self):
        self.velocidad+= 10
        self.combustible -=10
        if self.combustible<0:
            self.combustible=0
        print(f"Velocidad: {str(self.velocidad)} Combustible: {str(self.combustible)}")
        
class Moto(Vehiculo):
    def __init__(self,marca):
        super().__init__(marca)
    def acelerar(self):
        self.velocidad+=10
        self.combustible -=5
        if self.combustible<0:
            self.combustible=0
            print("Se ha quedado sin gasolina, después de un tiempo el vehículo se detuvo")
            self.velocidad=0
        if self.velocidad>120:
            self.velocidad=120
        print(f"Velocidad: {str(self.velocidad)} Combustible: {str(self.combustible)}")
                

motos = []
carros = []

while True:
    print("1) Añadir vehículo\n")
    print("2) Mover un vehículo\n")
    print("3) Mostrar los vehículos\n")
    print("4) Salir del sistema\n") 
    des = int(input("Elija una opción: \n"))
    if des == 1:
        print("1) Moto")
        print("2) Carro")
        des3 = int(input("Qué quiere crear?:  "))
        if des3 == 1:
            marca = input("Marca del vehículo: ")
            n = Moto(marca)
            motos.append(n)
            print(f" Moto de marca {marca} añadida.")
        elif des3 == 2:
            marca = input("Marca del vehículo: ")
            n = Carro(marca)
            carros.append(n)
            print(f" Carro de marca {marca} añadido.")
        else:
               print("Valor inválido.")
    if des == 2:
        print("1) Moto")
        print("2) Carro") 
        a=int(input("Que desea mover, una moto o un carro?\n"))
        print("Elija su vehículo: ")
        if a==1:
            for i, r in enumerate(motos):
                print(i, r)
            i=int(input("Que vehiculo desea tomar?"))
            print("1) Acelerar\n")
            print("2) Frenar\n")
            print("3) Recargar\n\n")
            des2=int(input("Elija: "))
            if des2==1:
                motos[i].acelerar()
            elif des2==2:
                motos[i].frenar()
            elif des2==3:
                motos[i].recargar()
            else:
                print("Valor no válido.")
                break
                
        elif a==2:
            for i, r in enumerate(carros):
                print(i, r)
            i=int(input("Que vehiculo desea tomar?"))
            print("1) Acelerar\n")
            print("2) Frenar\n")
            print("3) Recargar\n\n")
            des2=int(input("Elija: "))
            if des2==1:
                carros[i].acelerar()
            elif des2==2:
                carros[i].frenar()
            elif des3==3:
                carros[i].recargar()
            else:
                print("Valor no válido.")
                break
    elif des == 3:
        if motos or carros:
            for r in enumerate(carros):
                print(r,"\n")
            for r in enumerate(motos):
                print(r,"\n")
        else:
            print("No hay ninguna instancia creada")
    elif des==4:
        break
    else:
        print("Valor inválido")