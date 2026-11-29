#!/usr/bin/python3

import sys, os, shutil, re

if len(sys.argv) != 2:
    sys.exit('Pozivanje:...')

putanja_dir = sys.argv[1]
# ~/Desktop/la
# ~/Desktop/backup_la
dir_komponenta = os.path.dirname(putanja_dir)
naziv_komponenta = os.path.basename(putanja_dir)
putanja_backup_dir = os.path.join(dir_komponenta, 'backup_' + naziv_komponenta)

putanja_backup_dir = shutil.copytree(putanja_dir, putanja_backup_dir, dirs_exist_ok=True)

automat_naziv = re.compile(r'[A-Z0-9]')
for putanja, lista_dir, lista_dat in os.walk(putanja_backup_dir):
    for naziv_dir in lista_dir:
        if automat_naziv.match(naziv_dir) is None:
            shutil.rmtree(os.path.join(putanja, naziv_dir))

    for naziv_dat in lista_dat:
        if automat_naziv.match(naziv_dat) is None:
            os.remove(os.path.join(putanja, naziv_dat))