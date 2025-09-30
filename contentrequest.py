import requests
from bs4 import BeautifulSoup
import json

#all get functions are pretty much the same besides what element is being found
def get_cnn_headlines(limit = 10):
    #get url and put contents through html parser
    r = requests.get("https://www.cnn.com/us")
    soup = BeautifulSoup(r.text, 'html.parser')

    
    seen = set()
    headlines = []
    #find headlines specific to news site
    for a in soup.find_all("a" ,class_="container__link container__link--type-article container_lead-plus-headlines__link", limit=limit):
        div = a.find("div", class_="container__text container_lead-plus-headlines__text")
        if div:
            #get text and link 
            text = div.get_text(strip=True)
            link = a["href"]
            #have a set to filter through headlines in case of duplicates
            if text not in seen:
                seen.add(text)
                if link.startswith("/"):
                    link = "https://www.cnn.com" + link
                headlines.append((text, link))

    return headlines

#fox had lots of different elements for their healines
def target_tag(tag):
         return (
        (tag.name == "h2" and tag.get("class") == ["title"]) or
        (tag.name == "h4" and tag.get("class") == ["title"])
    )
def get_fox_headlines(limit = 10):
    r = requests.get("https://www.foxnews.com/us")
    soup = BeautifulSoup(r.text, 'html.parser')

    seen = set()
    headlines = []
   
    for div in soup.find_all(target_tag, limit=limit):
        a = div.find("a", href=True)
        if a:
            text = div.get_text(strip=True)
            link = a["href"]
        
            if text not in seen:
                seen.add(text)
                if link.startswith("/"):
                    link = "https://www.foxnews.com" + link
                headlines.append((text, link))

    return headlines
def get_msnbc_headlines(limit = 10):
    r = requests.get("https://www.msnbc.com")
    soup = BeautifulSoup(r.text, 'html.parser')

    seen = set()
    headlines = []

    for div in soup.find_all("div" ,class_=["headline-item-container three-to-two-media", "headline-item-container headline-container-small three-to-two-media"], limit=limit):
        a = div.find("a", href=True)
        if a:
            text = div.get_text(strip=True)
            link = a["href"]
        
            if text not in seen:
                seen.add(text)
                if link.startswith("/"):
                    link = "https://www.msnbc.com" + link
                headlines.append((text, link))

    return headlines

#reddit was a little different, ahd to look up ways to filter through pages for stuff and found the json api and hwo to use it
#basically same as the news headline getters, finds post on page gets the title, link, and image of the post
def get_reddit(limit=20):
    url = "https://www.reddit.com/r/food/new/.json?limit={}".format(limit)
    headers = {"User-Agent": "Mozilla/5.0"}  
    r = requests.get(url, headers=headers).json()
    
    
    posts_with_thumbnail = []
    for post in r["data"]["children"]:
        data = post["data"]
        title = data["title"]
        link = "https://www.reddit.com" + data["permalink"]

        img_url = None
        if "preview" in data:
            img_url = data["preview"]["images"][0]["source"]["url"].replace("&amp;", "&")
        elif data["url"].endswith((".jpg", ".png", ".jpeg")):
            img_url = data["url"]

        if img_url:
            posts_with_thumbnail.append((title, link, img_url))

    return posts_with_thumbnail


print(get_cnn_headlines())
print("\n")
print(get_fox_headlines())
print("\n")
print(get_msnbc_headlines())
print("\n")
print(get_reddit())

