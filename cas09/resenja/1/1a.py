#!/usr/bin/python3

'''
Direktna konstrukcija automata: 
    - moguca stanja: P (paran broj jedinica), N (neparan broj jedinica)
    - pocetno stanje - P: na pocetku je broj jedinica jednak nuli
    - zavrsno stanje - P: rec prihvatamo ukoliko sadrzi paran broj jedinica
    - ako smo u stanju P i procitamo 1 prelazimo u stanje N, inace ostajemo u stanju P
    - ako smo u stanju N i procitamo 1 prelazimo u stanje P, inace ostajemo u stanju N

Kontruisani automat je potpun i deterministicki
'''

import re, sys

rec = input('Unesite rec: ')

poklapanje = re.fullmatch(r'(0|1)+', rec)
if poklapanje is None:
    sys.exit('Rec nije binarna!')

prelazi = {
    ('P', 0) : 'P', 
    ('P', 1) : 'N', 
    ('N', 0) : 'N', 
    ('N', 1) : 'P'
}

pocetno_stanje = 'P'
zavrsno_stanje = 'P'
tekuce_stanje = pocetno_stanje
for slovo in rec:
    cifra = int(slovo)
    if (tekuce_stanje, cifra) in prelazi:
        tekuce_stanje = prelazi[(tekuce_stanje, cifra)]
    else:
        sys.exit('Automat ne prihvata rec!')

if tekuce_stanje == zavrsno_stanje:
    print('Automat prihvata rec!')
else:
    print('Automat NE prihvata rec!')