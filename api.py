import requests
from bs4 import BeautifulSoup as bs
import json
from flask import Flask,Response

url = "https://quotes.toscrape.com/"
resp = requests.get(url)
soup = bs(resp.text, "html.parser")

app = Flask(__name__)
app.config["JSON_AS_ASCII"] = False

def get_quotes_with_tags(soup):
    data = []

    for quote in soup.select("div.quote"):
        text = quote.select_one("span.text").text.strip()
        autor = quote.select_one("small.author").text.strip()
        tags = [t.text.strip() for t in quote.select("a.tag")]

        data.append({
            "texto": text,
            "autor":autor,
            "tags": tags
        })

    return data

@app.route("/quotes")
def quotes():
    data = get_quotes_with_tags(soup)
    return Response(
        json.dumps(data, ensure_ascii=False),
        mimetype="application/json"
    )

if __name__ == "__main__":
    app.run(debug=True)