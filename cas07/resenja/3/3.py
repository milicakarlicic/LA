#!/usr/bin/python3

import sys, re, os

if len(sys.argv) != 2:
    sys.exit('Pozivanje: ./3.py putanja_do_dir')

putanja_do_dir = sys.argv[1]

if not os.path.isdir(putanja_do_dir):
    sys.exit('Nije dir!')

# {mr22022: ['py', 'cpp', None, None]}
# domaci: {(mr22022, 1) -> 'py'}
studenti = {}
automat_alas = re.compile(r'm[irmslp]\d{5}')
automat_zadatak = re.compile(r'([1-4])\.(cpp|c|java|py)')
for alas in os.listdir(putanja_do_dir):
    if automat_alas.fullmatch(alas) is None:
        continue

    putanja_alas = os.path.join(putanja_do_dir, alas)
    if not os.path.isdir(putanja_alas):
        continue

    studenti[alas] = [None, None, None, None]
    for resenje in os.listdir(putanja_alas):
        rezultat = automat_zadatak.fullmatch(resenje)
        if rezultat is None:
            continue
        rb_zadatka = int(rezultat.group(1))
        ekstenzija = rezultat.group(2)
        studenti[alas][rb_zadatka - 1] = ekstenzija

# tabelarni prikaz
# mr22011   py - java -
for alas in studenti:
    print(alas, end = '     ')
    for i in range(4):
        ekstenzija = studenti[alas][i]
        if ekstenzija is not None:
            print(ekstenzija, end = ' ')
        else:
            print('-', end = ' ')
    print()
