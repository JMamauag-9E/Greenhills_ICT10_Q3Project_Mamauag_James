from pyscript import display, document

def players(e):
    document.getElementById('output').innerHTML = ' '

    classmates = [
        '1) Abayon','2) Antes','3) Apostol','4) Banaag', '5) Barrientos','6) Casal','7) Coeli','8) David','9) Dela Cruz F.','10) Dela Cruz L.','11) De Mata','12) Dellejero','13) Fukuda','14) Gozum','15) Ibay','16) Lim','17) Lozano','18) Mamauag','19) Navarro','20) Precones','21) Ramos','22) Sidhu','23) Tiu','24) Villamayor','25) Zaragoza']

    for classmate in classmates:
        display(classmate, target='output') # This will output all of the classmates.