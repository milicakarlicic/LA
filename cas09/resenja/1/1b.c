#include <stdio.h>
#include <stdlib.h>

#define MAX 100
#define P 0
#define N 1

int main() {
    // drugi nacin: switch naredba po tekucem stanju
    int prelazi[2][2] = {
        {P, N}, {N, P}
    };
    int pocetno_stanje = P;
    int zavrsno_stanje = P;
    int tekuce_stanje = pocetno_stanje;

    char rec[MAX];
    printf("Unesite rec: ");
    scanf("%s", rec);

    for (int i = 0; rec[i] != '\0'; i++) {
        if (rec[i] != '0' && rec[i] != '1') {
            printf("Rec nije binarna!\n");
            return 1;
        }
        int cifra = rec[i] - '0';
        tekuce_stanje = prelazi[tekuce_stanje][cifra];
    }

    if(tekuce_stanje == zavrsno_stanje)
        printf("Automat prihvata rec!\n");
    else
        printf("Automat NE prihvata rec!\n");

    return 0;
}
