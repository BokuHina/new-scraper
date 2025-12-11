from bs4 import BeautifulSoup, XMLParsedAsHTMLWarning
import warnings
import requests
import datetime
import json
import pandas as pd
import openpyxl

link = "https://tsn.ua/ru/rss/full.rss"
warnings.filterwarnings("ignore", category=XMLParsedAsHTMLWarning)
now = datetime.datetime.today()

def time_pars(time):
    parsed_time = time.text
    parsed_time = parsed_time[5:-6]
    return parsed_time

def text_only(new):
    new = new.text
    pass

def make_dict(news):
    dict_new = []
    for new in news:
        title = new.find("title").text
        description = new.find("description").text
        time = time_pars(new.find("pubDate"))
        url = new.find("link").text
        dict_new.append({
            "Title" : title,
            "Discription" : description,
            "Time" : time,
            "URL" : url
        })
    return dict_new

def sort_by_time(list_dict):
    resoult = []
    for d in list_dict:
        time = d.get('Time')
        time = datetime.datetime.strptime(time, "%d %b %Y %H:%M:%S")
        if time >= (now - datetime.timedelta(hours=1)):
            resoult.append(d)
    return resoult
 
def select_news(link):
    request = requests.get(link)
    soup = BeautifulSoup(request.text, "xml")
    news = soup.find_all("item")
    new_dict  = make_dict(news)
    new_dict = sort_by_time(new_dict)
    return new_dict

news = select_news(link)
df = pd.DataFrame(news)
print(df)
df.to_excel('news_table.xlsx', index=False)
with open ("news.json", "r", encoding="utf-8") as json_file:
    json_file = json.load(json_file)
    

json_file["news"] = news

with open  ("news.json", "w", encoding="utf-8") as f:
    json.dump(json_file, f, ensure_ascii=False, indent=2)