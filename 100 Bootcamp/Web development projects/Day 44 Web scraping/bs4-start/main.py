from bs4 import BeautifulSoup
#import lxml

with open("website.html") as file:
    contents = file.read()

soup = BeautifulSoup(contents, 'html.parser') #'lxml depending on differnet browser

print(soup.title) #nazwa nagłówka(?) tag'a w html, wyswietla caly obiekt
print(soup.title.name) #

print(soup)
print(soup.prettify()) #cały kod ale indented

print(soup.a) #PIERWSZY a tag
all_anchor_tags = soup.find_all(name = "a")
print(all_anchor_tags)



for tag in all_anchor_tags:
    print(tag.getText()) # retrieve text inside the document or tag
    print(tag.get("href")) #i can get a value of any attribute for example attribute href

heading = soup.find(name = "h1", id="name")
print(heading) # only headings 1 with id name

section_heading = soup.find(name="h3", class_ = "heading")
print(section_heading.get("class"))


#CSS selector, showed in previous days of CSS
company_url = soup.select_one(selector="p a") #wyszkuje kombinacje p tag i a tag

#albo szukanie po id (selector="#name")


company_name = soup.select_one(selector="#name")
print(company_url)


headings = soup.select_one(".heading") #selecting a html class
print(headings)
