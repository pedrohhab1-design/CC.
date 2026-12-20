

#include <stdio.h>



int main () {
	int idade = 18;
	char nome[] = "Arthur Oliveira";
	char cidade[] = "Arapiraca";
	
	printf("Ola sou %s tenho %i anos e nasci em %s", nome, idade, cidade);
	}



// #include <stdio.h>

int main()
{
    int n = 8;
    printf("Hello World  %p \n" , &n);
    printf("Hello World %i \n", n);
    
    char *p = "Novo";
    
    // equivalentes (imprime string recebendo endereço ou imprime char recebendo endereço com base no primeiro char)
    printf("%s", p);
    
    printf("%c", *p);
    printf("%c", *(p + 1));
    printf("%c", *(p + 2));
    printf("%c", *(p + 3));
    // %s simplifica recebendo diretamente endereço do 1o char
    printf("%s", p); // "Novo"
    printf("%s", p + 1); // "_ovo"
    printf("%s", p + 2); // "__vo"
    
    printf("%s\n", p);
    
    printf("%c", *p);
    printf("%c", *(p + 1));
    printf("%c", *(p + 2));
    printf("%c\n", *(p + 3));
    
    printf("%s\n", p);
    printf("%s\n", p + 1);
    printf("%s\n", p + 2);
    printf("%s\n", p + 3);
      

    return 0;
}


// PAREI AULA EM 1H (MEMÓRIA)
