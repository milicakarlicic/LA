#!/usr/bin/python3

import json, re, sys

##################################################

def procitaj_prelaze(prelazi_json, stanja, azbuka):
    prelazi = {}

    automat_prelaz = re.compile(r'\s*([0-9]+)\s*,\s*([a-z])\s*,\s*([0-9]+)\s*')
    for prelaz in prelazi_json:
        poklapanje = automat_prelaz.fullmatch(prelaz)
        if poklapanje is None:
            sys.exit('Neispravan prelaz!')
        prvo_stanje = int(poklapanje.group(1))
        slovo = poklapanje.group(2)
        drugo_stanje = int(poklapanje.group(3))
        
        if prvo_stanje not in stanja or drugo_stanje not in stanja:
            sys.exit('Stanje nije definisano!')
        if slovo not in azbuka:
            sys.exit('Slovo nije definisano!')

        kljuc = (prvo_stanje, slovo)
        if kljuc in prelazi:
            sys.exit('Automat nije deterministicki!')

        prelazi[kljuc] = drugo_stanje 

    return prelazi

##################################################

try:
    with open('automat.json') as f:
        automat = json.load(f)
except:
    sys.exit('Neispravno otvaranje datoteke ili citanje JSON-a!')

# azbuka
azbuka = automat['azbuka'] 
poklapanje = re.fullmatch(r'\s*([a-z])\s*-\s*([a-z]\s*)', azbuka)
prvo_slovo = poklapanje.group(1)
drugo_slovo = poklapanje.group(2)
azbuka = [chr(i) for i in range(ord(prvo_slovo), ord(drugo_slovo) + 1)]

# stanja
stanja = automat['stanja']
poklapanje = re.split(r'\s+', stanja)
stanja = [int(stanje) for stanje in poklapanje]

# pocetna stanja
pocetna_stanja = automat['pocetna_stanja']
poklapanje = re.split(r'\s+', pocetna_stanja)
if len(poklapanje) != 1:
    sys.exit('Automat nije deterministicki!')
pocetno_stanje = int(poklapanje[0]) 
if pocetno_stanje not in stanja:
    sys.exit('Stanje nije definisano!')

# zavrsna stanja
zavrsna_stanja = automat['zavrsna_stanja']
poklapanje = re.split(r'\s+', zavrsna_stanja)
zavrsna_stanja = [int(stanje) for stanje in poklapanje]
for stanje in zavrsna_stanja:
    if stanje not in stanja:
        sys.exit('Stanje nije definisano!')

# prelazi
prelazi_json = automat['prelazi']
prelazi = procitaj_prelaze(prelazi_json, stanja, azbuka)

print('Automat jeste deterministicki! :)')

# b), c) domaci