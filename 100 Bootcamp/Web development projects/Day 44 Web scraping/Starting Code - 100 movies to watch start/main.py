import requests
from bs4 import BeautifulSoup
import re #regex
URL = "https://web.archive.org/web/20200518073855/https://www.empireonline.com/movies/features/best-movies-2/"

# Write your code below this line 👇


response = requests.get(URL)

top100_page = response.text


soup = BeautifulSoup(top100_page, "html.parser")

movie_titles_ranking = soup.find_all(name="h3", class_ = "title") #find() zawsze zwraca tylko pierwsze dopasowanie na całej

print(movie_titles_ranking)

movie_titles = []
movie_ranking = []

for article_tag in movie_titles_ranking:
    text = article_tag.getText()
    match = re.match(r"(\d+)[):.]\s*(.+)", text) #jeden z tytulow nie ma nawiasu, uzyty regex
    if match:
        movie_ranking.append(int(match.group(1)))
        movie_titles.append(match.group(2))
print(movie_titles)
print(movie_ranking)

dict_ranking = dict(zip(movie_titles, movie_ranking))


dict_ranking = dict(sorted(dict_ranking.items(), key=lambda item: item[1]))
print(dict_ranking)

with open("movies.txt", mode="w", encoding="utf-8") as file: #write mode
        for movie, rank in dict_ranking.items(): #iterating over keys and values
             file.write(f"{rank} {movie}\n")