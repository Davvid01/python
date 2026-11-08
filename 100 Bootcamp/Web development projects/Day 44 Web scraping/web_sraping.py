from bs4 import BeautifulSoup
import requests

response = requests.get("https://news.ycombinator.com/")

yc_web_page = response.text

#print(yc_web_page) #a whole web page

soup = BeautifulSoup(yc_web_page, "html.parser")


article_tag  = soup.find(name="span", class_ = "titleline") #find() zawsze zwraca tylko pierwsze dopasowanie na całej
print(article_tag.a.getText())  # tylko tekst z pierwszego <a>

articles = soup.find_all(name="span", class_ = "titleline")
article_texts = []
article_links = []
for article_tag in articles:
    text = article_tag.a.getText()
    article_texts.append(text)
    links = article_tag.a.get("href")
    article_links.append(links)


article_upvote = [int(score.getText().split()[0]) for score in soup.find_all(name="span", class_ = "score")]

max_value = max(article_upvote)
index_max_value = article_upvote.index(max_value)
print(article_texts[index_max_value])
print(article_links[index_max_value])
print(article_upvote[index_max_value])








