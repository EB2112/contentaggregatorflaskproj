from flask import Flask, render_template
import requests
from bs4 import BeautifulSoup
from contentrequest import get_cnn_headlines, get_fox_headlines, get_msnbc_headlines, get_reddit

app = Flask(__name__)




@app.route('/')
def show_news():
    
    cnnheadlines = get_cnn_headlines()
    foxheadlines = get_fox_headlines()
    msnbcheadlines = get_msnbc_headlines()

    headlines = {
        "CNN" : cnnheadlines,
        "FOX": foxheadlines,
        "MSNBC": msnbcheadlines
    }
    reddit_headlines = get_reddit()
    return render_template("headlines.html", headlines= headlines, reddit_headlines=reddit_headlines)


   