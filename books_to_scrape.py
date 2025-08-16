from bs4 import BeautifulSoup
import requests
import pandas as pd
html_text=requests.get("https://books.toscrape.com/catalogue/category/books/fantasy_19/index.html").text
soup=BeautifulSoup(html_text,"lxml")
elements=soup.find_all("li",class_="col-xs-6 col-sm-4 col-md-3 col-lg-3")


data=[]
for element in elements:
   
    
    book_name=element.find("h3").text
    book_price=element.find("p",class_="price_color").text[2:]
    book_stars=element.find("p").get("class")[1]
    data.append({
        "book_name":book_name,"book_price":book_price,"book-rating":book_stars
    })

df=pd.DataFrame(data)








