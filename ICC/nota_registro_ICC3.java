

import java.util.Scanner;

public class Main
{
	public static void main(String[] args) {
	    Scanner scanner = new Scanner(System.in);
		double salario, vendas, total;
		
		System.out.print("Digite seu nome: ");
		String nome = scanner.next();
		
		System.out.print("Qual o seu salario fixo: R$");
		salario = scanner.nextDouble();
		
		System.out.print("Qual o valor total das vendas: R$");
		vendas = scanner.nextDouble();
		
		total = salario + (vendas * 0.15);
		
		System.out.println("=====================================");
		System.out.printf(nome + ", O seu salario foi de: R$" + "%.2f", total);
		
	}
}




/---------------------------------------------------/


import java.util.Scanner;

public class Main
{
	public static void main(String[] args) {
		Scanner scanner = new Scanner(System.in);
		System.out.print("Insira a nota do aluno: ");
		double nota = scanner.nextDouble();
		System.out.println("=============================");
		
		if (nota <= 4) {
		    System.out.println("Aluno Reprovado!");
		} else if (nota > 4 && nota <= 6) {
		    System.out.println("Aluno em Recuperação!");
		} else if (nota > 6  && nota <= 10) {
		    System.out.println("Aluno Aprovado!");
		} else {
		    System.out.println("Nota invalida! \nInsira uma nota de 0 a 10");
		}
	}
}

\----------------------------------------------------------------------\



import java.util.Scanner;

public class Main
{
	public static void main(String[] args) {
		Scanner scanner = new Scanner(System.in);
		System.out.print("Insira a nota do aluno: ");
		double nota = scanner.nextDouble();
		String situacao;
		System.out.println("=============================");
		
		if (nota <= 4) {
		    situacao = "R";
		} else if (nota > 4 && nota <= 6) {
		    situacao = "C";
		} else if (nota > 6  && nota <= 10) {
		    situacao = "A";
		} else {
		    situacao = "E";
		}
		
		
		switch (situacao) {
		    case "R":
		        System.out.println("Aluno Reprovado!");
		        break;
		    case "C":
		        System.out.println("Aluno em Recuperação!");
		        break;
		    case "A":
		        System.out.println("Aluno Aprovado!");
		        break;
		    default:
		        System.out.println("Nota invalida! \nInsira uma nota de 0 a 10");
		        break;
		   
		}
		
		
		
		
		
	}
}

\----------------------------------------------------------------------\


import java.util.Random;
import java.util.Scanner;

public class Main
{
	public static void main(String[] args) {
	    Random rnd = new Random();
	    Scanner scanner = new Scanner(System.in);
	    
	    int numero, x;
	    x = rnd.nextInt(101);
	    
	    System.out.println("Descubra o número entre 0 e 100");
	    System.out.println("===================================");
	    
	    do {
	        System.out.print("Digite um numero: ");
	        numero = scanner.nextInt();
	        
	        if (numero > x) {
	            System.out.println("Maior que X");
	        } else if (numero < x) {
	            System.out.println("Menor que X");
	        } else {
                System.out.println("===================================");
	            System.out.println("Parabens! você descobriu o numero! " + x);
	        }
	        
	    } while (x != numero);
	    
	    
	}
}
