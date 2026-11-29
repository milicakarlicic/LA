# egrep -o "a+"
# egrep -oh "a+" 1.txt | sort
# egrep -ohn "a+" *.txt |   head -10

import re, os

import re
import os

def grep(komanda):
    poklapanje = re.fullmatch(
        r'egrep\s+-(?P<opcije>[ohn]+)\s+"(?P<regex>.*?)"\s*(?P<dat>\S+)?',
        komanda
    )

    if poklapanje is None:
        return None

    opcije = poklapanje.group('opcije')
    regex = poklapanje.group('regex')
    dat = poklapanje.group('dat')

    # odredjivanje datoteka za obradu
    if dat is None:
        datoteke = [None]
    elif dat.startswith('*'):
        ekstenzija = dat[1:]
        datoteke = []

        for putanja_dir, _, lista_dat in os.walk('.'):
            for ime_dat in lista_dat:
                if ime_dat.endswith(ekstenzija):
                    datoteke.append(os.path.join(putanja_dir, ime_dat))
    else:
        datoteke = [dat]

    lista_poklapanja = []

    for datoteka in datoteke:

        if datoteka is None:
            sadrzaj = input()
        else:
            with open(datoteka) as f:
                sadrzaj = f.read()

        broj_reda = 0

        for linija in re.split(r'\n', sadrzaj):
            broj_reda += 1

            poklapanja = re.findall(regex, linija)

            for p in poklapanja:
                rezultat = p

                if 'n' in opcije:
                    rezultat = f'{broj_reda}:{rezultat}'

                if datoteka is not None and 'h' not in opcije:
                    rezultat = f'{datoteka}:{rezultat}'

                lista_poklapanja.append(rezultat)

    return lista_poklapanja

def sort(komanda, rezultat):
    poklapanje = re.fullmatch(r'sort', komanda)
    
    if poklapanje is None:
        return None
    
    rezultat.sort()
    return rezultat


def head(komanda, rezultat):
    poklapanje = re.fullmatch(r'head\s*(?P<broj>-[0-9]+)?', komanda)

    if poklapanje is None:
        return None

    broj = poklapanje.group('broj')

    if broj is not None:
        broj = int(broj[1:])
    else:
        broj = 10

    return rezultat[:broj]


def tail(komanda, rezultat):
    poklapanje = re.fullmatch(r'tail\s*(?P<broj>-[0-9]+)?', komanda)

    if poklapanje is None:
        return None

    broj = poklapanje.group('broj')

    if broj is not None:
        broj = int(broj[1:])
    else:
        broj = 10

    return rezultat[-broj:]