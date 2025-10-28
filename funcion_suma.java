package practice;
import java.util.Scanner;
public class funcion_suma{

	public static void suma(int a, int b) {
		int resultado = a + b;
		System.out.print(resultado);
	}
	public static void main(String[] args) {
		Scanner input = new Scanner(System.in);
		
		System.out.print("Introduzca el numero 1: ");
		int num1 = input.nextInt();
		System.out.print("Introduzca el numero 2: ");
		int num2 = input.nextInt();
		
		suma(num1,num2);
	}
}



