#!/usr/bin/python3

import sys
import re

if len(sys.argv) != 2:
    sys.exit('Pozivanje: ./2.py putanja_do_html')

putanja_do_dat = sys.argv[1]

if putanja_do_dat[-5:].lower() != '.html':
    sys.exit('Nije html!')

with open(putanja_do_dat) as datoteka:
    sadrzaj = datoteka.read()

# imenovane grupe: (?P<naziv>...)
regex = r'<td>\s*(?P<ime>[A-Z][a-z]+)\s+(?P<prezime>[A-Z][a-z]+)\s*</td>\s*'
regex += r'<td>\s*m[rmips](?P<godina>\d{2})(?P<indeks>\d{3})\s*</td>\s*'
regex += r'<td>\s*(?P<usmeni>[1-4]\d|50|\d)\s*</td>\s*'
regex += r'<td>\s*(?P<pismeni>[1-4]\d|50|\d)\s*</td>\s'

studenti = []
poklapanja = re.finditer(regex, sadrzaj)
for poklapanje in poklapanja:
    ime_prezime = poklapanje.group('ime') + ' ' + poklapanje.group('prezime')
    
    godina_upisa = '20' + poklapanje.group('godina')
    broj_indeksa = int(poklapanje.group('indeks'))
    indeks = str(broj_indeksa) + '/' + godina_upisa

    ukupni_poeni = int(poklapanje.group('usmeni')) + int(poklapanje.group('pismeni'))

    studenti.append((ime_prezime, indeks, ukupni_poeni))

studenti.sort(key = lambda student: student[2], reverse = True)
for student in studenti:
    print(student)