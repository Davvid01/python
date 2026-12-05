import utils

print(utils.add(2, 3))

import utils
print("main:", __name__)

#są to zmienne globalne pliku przypisywane
#kazdy plik .py jest modułem, a Ptthon tworzy w nim automatyczne kilka takich zmiennych
#np __main__, __file__, __doc__
print(__name__)   # __main__
print(__file__)   # ścieżka do pliku