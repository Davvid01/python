import requests
from bs4 import BeautifulSoup
import re #regex
URL = "https://form.jotform.com/123Studio/amazon"

# Write your code below this line 👇


response = requests.get(URL)

casting_card_page = response.text


soup = BeautifulSoup(casting_card_page, "html.parser")

print(soup)

#movie_titles_ranking = soup.find_all(name="h3", class_ = "title") #find() zawsze zwraca tylko pierwsze dopasowanie na całej

#print(movie_titles_ranking)

from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    # Uruchomienie Edge'a
    browser = p.chromium.launch(headless=False, channel="msedge")  
    page = browser.new_page()

    try:
        # Przejście do strony z formularzem
        page.goto(URL)
        
        # 1. Imię i Nazwisko
        page.fill("input[name='q4_imieI[first]']", "Dawid")
        page.fill("input[name='q4_imieI[last]']", "Debere")
        
        # 2. Płeć (wybór checkboxa - Mężczyzna)
        page.locator("input[id='input_586_1']").check(force=True)
        
        # 3. Data urodzenia
        page.fill("input[name='q343_dataUrodzenia']", "22.03.2001")
        
        # 4. Wiek
        page.fill("input[name='q48_wiekage']", "25")
        
        # 5. Wzrost
        page.fill("input[name='q51_wpiszPytanie51']", "188")

        print("Wszystkie pola zostały pomyślnie wypełnione!")

        # 6. Rozmiar odzieży

        page.click("label[id='label_input_587_4']")

    except Exception as e:
        print(f"\n[BŁĄD] Skrypt natrafił na problem: {e}")
    
    # Ten komunikat zatrzyma skrypt i nie pozwoli zamknąć przeglądarki,
    # dopóki sam nie wciśniesz Enter w terminalu.
    input("\nNaciśnij Enter w terminalu, aby zamknąć przeglądarkę i zakończyć skrypt...")
    
    try:
        browser.close()
    except:
        pass