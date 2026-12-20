
import java.util.Scanner;

public class main {
    public static void main(String[] args) {
        Scanner ler = new Scanner(System.in);
        int numero = ler.nextInt();
       
       System.out.println("Digite um numero: ");
       numero = ler.nextInt();
       ler.nextLine(); // Limpa o buffer do scanner
       System.out.println("O numero digitado foi: " + numero);


        ler.close();
    }
}
