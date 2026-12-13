from bs4 import BeautifulSoup
import requests
response=requests.get("https://news.ycombinator.com/")
ytwebpage=response.text
soup=BeautifulSoup(ytwebpage,"html.parser")
articles=soup.find_all("span",class_="titleline")
scores=soup.find_all("span",class_="score")
highest=0
for i in range(0,30):
    points=scores[i].getText().split()[0]
    points=int(points)
    if(points>highest):
        bestart=articles[i]
        highest=points
print("article with highest points is : ",bestart.a.getText())
print("its points : ",highest)
print("link : ",bestart.a["href"])
