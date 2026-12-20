
/******************************************************************************

vetor (int [] v = new int [10]) - analogo de uma lista

matriz (int [][] m = new int [3][3]) - analogo a uma tabela feita por 2 listas (mais pratico que python)

*******************************************************************************/




import java.util.Scanner;

public class Main
{
    
	public static void main(String[] args) {
	   Scanner ler = new Scanner(System.in);
	   int [][] matriz = new int [3][2];
	   int soma;
	   
	   System.out.println("Digite os elementos da matriz 2x2: ");
	   matriz [0][0] = ler.nextInt();
	   matriz [0][1] = ler.nextInt();
	   matriz [1][0] = ler.nextInt();
	   matriz [1][1] = ler.nextInt();
	   matriz [2][0] = ler.nextInt();
	   matriz [2][1] = ler.nextInt();
	   
	   soma = matriz [0][0] + matriz [0][1] + matriz [1][0] + matriz [1][1] + matriz [2][0] + matriz [2][1];
	   
	   System.out.println("A soma dos elementos da matriz é: " + soma);
	    
	    
		
	}
}


/******************************************************************************

for - int i = 0 (inicio) ; i <=100 (final); i++ (incremento +1)


*******************************************************************************/



public class Main
{
	public static void main(String[] args) {
	    
	    for (int i = 0 ; i <=100; i++){
	        System.out.println(i);
	        
	    }
	
	}
}






for - int i = 0 (inicio) ; i <=100 (final); i++ (incremento +1)



public class Main
{
	public static void main(String[] args) {
	    
	    for (int i = 0 ; i <=300; i+=3){
	        System.out.println(i);
	        
	    }
	
	}
}





public class Main
{
	public static void main(String[] args) {
	    
	    for (int i = 0 ; i <=300; i++){
	        if (i % 3 == 0) {
	            System.out.println(i);
	        }
	        
	        
	        
	    }
	
	}
}




import java.util.Scanner;

public class Main {
    	public static void main(String[] args) {
    	    Scanner ler = new Scanner(System.in);
    	    String[][] matriz = new String[4][4];
    	    
    	    //Leitura
    	    System.out.println("Preencha a matriz 4x4: ");
    	    for (int i = 0; i<4; i++) {
    	        for (int j = 0; j <4; j++) {
    	            System.out.println("Digite uma palavra para a posição [" + i + "] [" + j + "]: ");
    	            matriz[i][j] = ler.nextLine();
    	        }
    	    }
    		
    		// Impressão
    		
    		System.out.println("\nMatriz informada: ");
    		for (int i = 0; i<4; i++) {
    	        for (int j = 0; j <4; j++) {
    	            System.out.println(matriz[i][j] + "\t");
    	        }
    		System.out.println();
    	}
	}
}



/******************************************************************************

while - só começa se obedecer a condição

do while -executa 1 vez e verifica para continuar

*******************************************************************************/


import java.util.Scanner;

public class Main
{
	public static void main(String[] args) {
		Scanner ler = new Scanner(System.in);
		int num1 = ler.nextInt();
		int num2 = ler.nextInt();
		
		int i = 0;
		for (i = num1; i <= num2; i++) {
		    System.out.println(i);
		}
	}
}


