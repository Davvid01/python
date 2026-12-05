from flask import Flask

app = Flask(__name__) #by providing name Flask will check thaht this is the current file where app code is located

print(__name__)

@app.route("/") #python decorator, Will trigger this function only if user is trying to access the URL
def hello_world():
     return "<p>Hello, World!</p>"

@app.route("/bye")
def say_bye():
     return "This decorator trigger string if in  URL link is added bye after "/""

if __name__ == "__main__": #po to żeby serwer nie włączał się sam gdy ktoś zaimportuje ten moduł. Serwer wlaczy sie dopiero jak odapli sie bezposrenio ten plik
    app.run()


# Importowany moduł dostaje __name__ równe swojej nazwie, czyli nazwie pliku bez .py. Plik utils.py ma więc __name__ == "utils".

# Plik uruchomiony bezpośrednio dostaje __name__ == "__main__". Nie zależy to od nazwy pliku. Plik start.py, gra.py czy main.py dostaną wszystkie "__main__", jeśli odpalisz je przez python nazwa.py.

# Jedno doprecyzowanie: nazwa "__main__" nie jest nazwą pliku, tylko słowem kluczowym, które Python przypisuje programowi startowemu. Dlatego nie musi to być main.py.

# Przykład:

# python start.py    →  w start.py:  __name__ == "__main__"
# python utils.py    →  w utils.py:  __name__ == "__main__"

# A jeśli start.py zaimportuje utils.py, to w utils.py będzie __name__ == "utils".