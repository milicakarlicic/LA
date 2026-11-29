#!/usr/bin/python3

import re
import funkcije

# egrep -o "a+"
# egrep -oh "a+" 1.txt | sort
# egrep -ohn "a+" *.txt |   head -10

automat_pipe = re.compile(r'\s*\|\s*')
unos = input('Unesite komandu: ')
while unos != 'exit':
    komande = automat_pipe.split(unos)
    for komanda in komande:
        if komanda.startswith('egrep'):
            lista_poklapanja = funkcije.grep(komanda)
        elif komanda.startswith('sort'):
            lista_poklapanja = funkcije.sort(komanda, lista_poklapanja)
        elif komanda.startswith('head'):
            lista_poklapanja = funkcije.head(komanda, lista_poklapanja)
        elif komanda.startswith('tail'):
            lista_poklapanja = funkcije.tail(komanda, lista_poklapanja)
        else:
            print('Unesite validnu komandu!')

    for poklapanje in lista_poklapanja:
        print(poklapanje)

    unos = input('Unesite komandu: ')