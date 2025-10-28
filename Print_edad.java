package practice;

import java.util.Scanner;

public class Print_edad {
	public static void printEdad(int edad) { 
		System.out.print("Su edad es de " + edad + " años");
}

	public static void main(String[] args) {
		Scanner input = new Scanner(System.in);
		
		System.out.print("Ingrese su edad: ");
		int age = input.nextInt();
		
		printEdad(age);
		
	}

}
