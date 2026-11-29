import re, sys

def procitaj_sve_studente(putanja):
    # alas -> ime i prezime
    studenti = {}
    with open(putanja) as f:
        linije = f.readlines()
    
    automat_split = re.compile(r'\s*,\s*')
    for linija in linije:
        rez = automat_split.split(linija)
        studenti[rez[1].strip()] = rez[0]

    return studenti

def kreiraj_html_tabelu(putanja_dat, studenti, svi_studenti):
    try:
        f = open(putanja_dat, 'w')
        f.write('<html>')
        f.write('<table border = 1>')

        f.write('<tr>')
        f.write('<th>Ime i prezime</th>')
        f.write('<th>Alas</th>')
        f.write('<th>1. zadatak</th>')
        f.write('<th>2. zadatak</th>')
        f.write('<th>3. zadatak</th>')
        f.write('<th>4. zadatak</th>')
        f.write('</tr>')

        for alas in svi_studenti:
            f.write('<tr>')
            f.write(f'<td>{svi_studenti[alas]}</td>')
            f.write(f'<td>{alas}</td>')

            if alas in studenti:
                zadaci = studenti[alas] # ['py', None, None, None]
                for i in range(1, 5):
                    ekstenzija = zadaci[i - 1] 
                    if ekstenzija is None:
                        f.write('<td>-</td>')
                    else:
                        f.write(f'<td>{ekstenzija}</td>')
            else:
                for i in range(1, 5):
                    f.write('<td>-</td>')

            f.write('</tr>')

        f.write('</table>')
        f.write('</html>')
    except OSError:
        sys.exit('Problemi sa pisanjem u datoteku')
