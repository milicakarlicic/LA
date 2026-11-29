#!/usr/bin/python3

import sys, re, os
import obrada_podataka as op

if len(sys.argv) != 2:
    sys.exit('Pozivanje: ./1.py putanja_dir')

putanja_dir = sys.argv[1]

if not os.path.isdir(putanja_dir):
    sys.exit('Nije dir!')

# mr22022 -> 1.py 2.cpp 3-- 4--
# {mr22022: ['py', 'cpp', None, None]}
studenti = {}
automat_alas = re.compile(r'm[irmslp]\d{5}')
automat_zadatak = re.compile(r'([1-4])\.(cpp|c|java|py)')
for alas in os.listdir(putanja_dir):
    if automat_alas.fullmatch(alas) is None:
        continue

    putanja_alas = os.path.join(putanja_dir, alas)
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

svi_studenti = op.procitaj_sve_studente(os.path.join(putanja_dir, 'indeksi.txt'))
op.kreiraj_html_tabelu(os.path.join(putanja_dir, 'index.html'), studenti, svi_studenti)