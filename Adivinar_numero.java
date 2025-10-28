package practice;

import java.util.Scanner;

public class Adivinar_Numero {

    // Función que contiene el juego
    public static void jugar() {
        Scanner input = new Scanner(System.in);

        int numero = (int) (Math.random() * 100) + 1;
        int intento;

        System.out.println("Adivina un número del 1 al 100");


        do {
            System.out.print("Ingresa tu número: ");
            intento = input.nextInt();

            if (intento < numero) {
                System.out.println("El número a adivinar es mayor");
            } else if (intento > numero) {
                System.out.println("El número a adivinar es menor ");
            } else {
                System.out.println("Adiviinaste!");
            }

        } while (intento != numero);
    }

    public static void main(String[] args) {
        jugar();
    }
}