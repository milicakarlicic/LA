#!/usr/bin/python3

import re, sys

# (ab?)+
prelazi = {
    ('A', 'a'): 'B',
    ('B', 'a'): 'B',
    ('B', 'b'): 'C',
    ('C', 'a'): 'B'
}

pocetno_stanje = 'A'
zavrsna_stanja = {'B', 'C'}
tekuce_stanje = pocetno_stanje

rec = input('Unesite rec: ')
for slovo in rec:
    if (tekuce_stanje, slovo) in prelazi:
        tekuce_stanje = prelazi[(tekuce_stanje, slovo)]
    else:
        sys.exit('Automat NE prihvata rec!')

if tekuce_stanje in zavrsna_stanja:
    print('Automat prihvata rec!')
else:
    print('Automat NE prihvata rec!')